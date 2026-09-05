#!/usr/bin/env python3
"""Audit drift and optional monotonicity in time-series quantities."""

from __future__ import annotations

import argparse
from collections import Counter
import csv
import json
import math
from pathlib import Path
import sys
from typing import Iterable


def finite_float(value: str | None, label: str, row_number: int) -> float:
    try:
        result = float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(
            f"row {row_number}: {label!r} is missing or not numeric"
        ) from exc
    if not math.isfinite(result):
        raise ValueError(f"row {row_number}: {label!r} must be finite")
    return result


def validate_header(fieldnames: list[str] | None) -> list[str]:
    if not fieldnames:
        raise ValueError("CSV has no header")
    blank = [
        str(index) for index, name in enumerate(fieldnames, start=1) if not name.strip()
    ]
    if blank:
        raise ValueError(f"blank column name at position(s): {', '.join(blank)}")
    duplicates = sorted(
        name for name, count in Counter(fieldnames).items() if count > 1
    )
    if duplicates:
        raise ValueError(f"duplicate column names: {', '.join(duplicates)}")
    return fieldnames


def format_number(value: float | int | bool | None) -> str:
    if value is None:
        return "—"
    if isinstance(value, bool):
        return str(value).lower()
    if isinstance(value, int):
        return str(value)
    return f"{value:.8g}"


def parse_args(argv: Iterable[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Read a CSV time series, summarize drift, and optionally test "
            "conservation or monotonicity against explicit tolerances."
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
        "--expect",
        choices=("none", "conserved", "nonincreasing", "nondecreasing"),
        default="none",
        help="expected behavior for selected quantities (default: none)",
    )
    parser.add_argument(
        "--absolute-tolerance",
        type=float,
        default=0.0,
        help="absolute acceptance tolerance (default: 0)",
    )
    parser.add_argument(
        "--relative-tolerance",
        type=float,
        default=0.0,
        help="relative acceptance tolerance multiplied by series scale (default: 0)",
    )
    parser.add_argument(
        "--relative-floor",
        type=float,
        default=1e-30,
        help="initial magnitudes at or below this value have undefined relative drift",
    )
    parser.add_argument(
        "--allow-nonmonotone-time",
        action="store_true",
        help="audit rows in input order even if the time column is not strictly increasing",
    )
    parser.add_argument(
        "--fail-on-violation",
        action="store_true",
        help="return exit status 1 when --expect is violated",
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
    for name in ("absolute_tolerance", "relative_tolerance", "relative_floor"):
        value = getattr(args, name)
        if not math.isfinite(value) or value < 0.0:
            option = "--" + name.replace("_", "-")
            print(f"error: {option} must be nonnegative and finite", file=sys.stderr)
            return 2
    if args.fail_on_violation and args.expect == "none":
        print("error: --fail-on-violation requires --expect", file=sys.stderr)
        return 2

    try:
        with args.csv_file.open(newline="", encoding="utf-8-sig") as handle:
            reader = csv.DictReader(handle)
            fieldnames = validate_header(reader.fieldnames)
            if args.time not in fieldnames:
                raise ValueError(f"time column {args.time!r} is missing")
            quantity_names = args.quantities or [
                name for name in fieldnames if name != args.time
            ]
            if not quantity_names:
                raise ValueError("no quantity columns were selected")
            if len(set(quantity_names)) != len(quantity_names):
                raise ValueError("quantity columns must be unique")
            if args.time in quantity_names:
                raise ValueError("the time column cannot also be an audited quantity")
            missing = [name for name in quantity_names if name not in fieldnames]
            if missing:
                raise ValueError(f"missing quantity columns: {', '.join(missing)}")

            times: list[float] = []
            values = {name: [] for name in quantity_names}
            for row_number, raw in enumerate(reader, start=2):
                if None in raw:
                    raise ValueError(f"row {row_number}: too many CSV fields")
                times.append(finite_float(raw.get(args.time), args.time, row_number))
                for name in quantity_names:
                    values[name].append(finite_float(raw.get(name), name, row_number))
    except (OSError, csv.Error, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if len(times) < 2:
        print("error: at least two data rows are required", file=sys.stderr)
        return 2

    monotone_time = all(
        current > previous for previous, current in zip(times, times[1:])
    )
    if not monotone_time and not args.allow_nonmonotone_time:
        print(
            "error: time values must be strictly increasing "
            "(use --allow-nonmonotone-time to override)",
            file=sys.stderr,
        )
        return 2

    summaries: dict[str, dict[str, float | int | bool | str | None]] = {}
    expectation_results: list[bool] = []
    for name, series in values.items():
        initial = series[0]
        final = series[-1]
        departures = [value - initial for value in series]
        increments = [
            current - previous for previous, current in zip(series, series[1:])
        ]
        scale = max(abs(value) for value in series)
        initial_scale = abs(initial)
        acceptance_tolerance = args.absolute_tolerance + args.relative_tolerance * scale
        maximum_absolute_drift = max(abs(value) for value in departures)
        maximum_step_increase = max(
            (max(value, 0.0) for value in increments), default=0.0
        )
        maximum_step_decrease = max(
            (max(-value, 0.0) for value in increments), default=0.0
        )

        if args.expect == "conserved":
            test_metric: float | None = maximum_absolute_drift
            expectation_pass: bool | None = test_metric <= acceptance_tolerance
        elif args.expect == "nonincreasing":
            test_metric = maximum_step_increase
            expectation_pass = test_metric <= acceptance_tolerance
        elif args.expect == "nondecreasing":
            test_metric = maximum_step_decrease
            expectation_pass = test_metric <= acceptance_tolerance
        else:
            test_metric = None
            expectation_pass = None
        if expectation_pass is not None:
            expectation_results.append(expectation_pass)

        summaries[name] = {
            "samples": len(series),
            "initial": initial,
            "final": final,
            "minimum": min(series),
            "maximum": max(series),
            "final_absolute_drift": final - initial,
            "maximum_absolute_drift": maximum_absolute_drift,
            "final_relative_drift": (
                (final - initial) / initial_scale
                if initial_scale > args.relative_floor
                else None
            ),
            "maximum_relative_drift": (
                maximum_absolute_drift / initial_scale
                if initial_scale > args.relative_floor
                else None
            ),
            "maximum_normalized_drift": (
                maximum_absolute_drift / scale if scale > 0.0 else 0.0
            ),
            "maximum_step_increase": maximum_step_increase,
            "maximum_step_decrease": maximum_step_decrease,
            "acceptance_tolerance": acceptance_tolerance,
            "expectation": args.expect,
            "test_metric": test_metric,
            "expectation_pass": expectation_pass,
        }
        for metric, value in summaries[name].items():
            if isinstance(value, float) and not math.isfinite(value):
                print(
                    f"error: derived {metric} for {name!r} overflowed; "
                    "rescale the quantity or tolerances",
                    file=sys.stderr,
                )
                return 2

    overall_pass: bool | None = (
        all(expectation_results) if expectation_results else None
    )
    result = {
        "time_column": args.time,
        "time_start": times[0],
        "time_end": times[-1],
        "strictly_increasing_time": monotone_time,
        "expectation": args.expect,
        "absolute_tolerance": args.absolute_tolerance,
        "relative_tolerance": args.relative_tolerance,
        "relative_floor": args.relative_floor,
        "overall_pass": overall_pass,
        "quantities": summaries,
    }

    if args.format == "json":
        print(json.dumps(result, indent=2, allow_nan=False))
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
        if args.expect != "none":
            headers.extend(["test metric", "tolerance", "pass"])
        print("| " + " | ".join(headers) + " |")
        print("|" + "|".join("---" for _ in headers) + "|")
        for name, summary in summaries.items():
            row = [
                name,
                format_number(summary["initial"]),  # type: ignore[arg-type]
                format_number(summary["final"]),  # type: ignore[arg-type]
                format_number(summary["minimum"]),  # type: ignore[arg-type]
                format_number(summary["maximum"]),  # type: ignore[arg-type]
                format_number(summary["final_absolute_drift"]),  # type: ignore[arg-type]
                format_number(summary["maximum_absolute_drift"]),  # type: ignore[arg-type]
                format_number(summary["maximum_relative_drift"]),  # type: ignore[arg-type]
            ]
            if args.expect != "none":
                row.extend(
                    [
                        format_number(summary["test_metric"]),  # type: ignore[arg-type]
                        format_number(summary["acceptance_tolerance"]),  # type: ignore[arg-type]
                        format_number(summary["expectation_pass"]),  # type: ignore[arg-type]
                    ]
                )
            print("| " + " | ".join(row) + " |")
        print("")
        print(f"Strictly increasing {args.time}: {str(monotone_time).lower()}")
        if args.expect != "none":
            print(f"Expectation: {args.expect}")
            print(f"Overall pass: {str(overall_pass).lower()}")

    if args.fail_on_violation and overall_pass is False:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
