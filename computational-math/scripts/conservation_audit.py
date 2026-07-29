#!/usr/bin/env python3
"""Summarize drift in conserved or dissipative time-series quantities."""

from __future__ import annotations

import argparse
import csv
import json
import math
from pathlib import Path
import sys
from typing import Iterable


def finite_float(value: str, label: str, row_number: int) -> float:
    try:
        result = float(value)
    except ValueError as exc:
        raise ValueError(f"row {row_number}: {label!r} is not numeric") from exc
    if not math.isfinite(result):
        raise ValueError(f"row {row_number}: {label!r} must be finite")
    return result


def format_number(value: float | int | None) -> str:
    if value is None:
        return "—"
    if isinstance(value, int):
        return str(value)
    return f"{value:.8g}"


def parse_args(argv: Iterable[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Read a CSV time series and summarize initial/final values, extrema, "
            "and absolute/relative drift from the initial value."
        )
    )
    parser.add_argument("csv_file", type=Path, help="CSV file with a header row")
    parser.add_argument(
        "--time",
        default="time",
        help="time or step column (default: time)",
    )
    parser.add_argument(
        "--quantities",
        nargs="+",
        help="columns to audit (default: every column except the time column)",
    )
    parser.add_argument(
        "--relative-floor",
        type=float,
        default=1e-30,
        help="initial magnitudes at or below this value have undefined relative drift",
    )
    parser.add_argument(
        "--format",
        choices=("markdown", "json"),
        default="markdown",
        help="output format (default: markdown)",
    )
    return parser.parse_args(argv)


def main(argv: Iterable[str] | None = None) -> int:
    args = parse_args(argv)
    if not math.isfinite(args.relative_floor) or args.relative_floor < 0.0:
        print("error: --relative-floor must be nonnegative and finite", file=sys.stderr)
        return 2

    try:
        with args.csv_file.open(newline="", encoding="utf-8") as handle:
            reader = csv.DictReader(handle)
            if not reader.fieldnames:
                raise ValueError("CSV has no header")
            if args.time not in reader.fieldnames:
                raise ValueError(f"time column {args.time!r} is missing")
            quantity_names = args.quantities or [
                name for name in reader.fieldnames if name != args.time
            ]
            if not quantity_names:
                raise ValueError("no quantity columns were selected")
            missing = [name for name in quantity_names if name not in reader.fieldnames]
            if missing:
                raise ValueError(f"missing quantity columns: {', '.join(missing)}")

            times: list[float] = []
            values = {name: [] for name in quantity_names}
            for row_number, raw in enumerate(reader, start=2):
                times.append(finite_float(raw[args.time], args.time, row_number))
                for name in quantity_names:
                    values[name].append(finite_float(raw[name], name, row_number))
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if len(times) < 2:
        print("error: at least two data rows are required", file=sys.stderr)
        return 2

    monotone_time = all(current > previous for previous, current in zip(times, times[1:]))
    summaries: dict[str, dict[str, float | int | None]] = {}
    for name, series in values.items():
        initial = series[0]
        final = series[-1]
        departures = [value - initial for value in series]
        scale = max(abs(value) for value in series)
        initial_scale = abs(initial)
        summaries[name] = {
            "samples": len(series),
            "initial": initial,
            "final": final,
            "minimum": min(series),
            "maximum": max(series),
            "final_absolute_drift": final - initial,
            "maximum_absolute_drift": max(abs(value) for value in departures),
            "final_relative_drift": (
                (final - initial) / initial_scale
                if initial_scale > args.relative_floor
                else None
            ),
            "maximum_relative_drift": (
                max(abs(value) for value in departures) / initial_scale
                if initial_scale > args.relative_floor
                else None
            ),
            "maximum_normalized_drift": (
                max(abs(value) for value in departures) / scale
                if scale > args.relative_floor
                else 0.0
            ),
        }

    result = {
        "time_column": args.time,
        "time_start": times[0],
        "time_end": times[-1],
        "strictly_increasing_time": monotone_time,
        "quantities": summaries,
    }

    if args.format == "json":
        print(json.dumps(result, indent=2))
    else:
        headers = [
            "quantity",
            "initial",
            "final",
            "min",
            "max",
            "final drift",
            "max |drift|",
            "max relative drift",
        ]
        print("| " + " | ".join(headers) + " |")
        print("|" + "|".join("---" for _ in headers) + "|")
        for name, summary in summaries.items():
            row = [
                name,
                format_number(summary["initial"]),
                format_number(summary["final"]),
                format_number(summary["minimum"]),
                format_number(summary["maximum"]),
                format_number(summary["final_absolute_drift"]),
                format_number(summary["maximum_absolute_drift"]),
                format_number(summary["maximum_relative_drift"]),
            ]
            print("| " + " | ".join(row) + " |")
        print("")
        print(f"Strictly increasing {args.time}: {str(monotone_time).lower()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
