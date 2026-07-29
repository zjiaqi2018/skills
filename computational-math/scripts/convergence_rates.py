#!/usr/bin/env python3
"""Calculate observed convergence orders from CSV refinement data."""

from __future__ import annotations

import argparse
import csv
import json
import math
from pathlib import Path
import sys
from typing import Iterable


def positive_float(value: str, label: str, row_number: int) -> float:
    try:
        result = float(value)
    except ValueError as exc:
        raise ValueError(f"row {row_number}: {label!r} is not numeric") from exc
    if not math.isfinite(result) or result <= 0.0:
        raise ValueError(f"row {row_number}: {label!r} must be positive and finite")
    return result


def fitted_slope(scales: list[float], errors: list[float]) -> float | None:
    if len(scales) < 2:
        return None
    x = [math.log(value) for value in scales]
    y = [math.log(value) for value in errors]
    x_mean = sum(x) / len(x)
    y_mean = sum(y) / len(y)
    denominator = sum((value - x_mean) ** 2 for value in x)
    if denominator == 0.0:
        return None
    return sum((xv - x_mean) * (yv - y_mean) for xv, yv in zip(x, y)) / denominator


def format_number(value: float | None) -> str:
    if value is None:
        return "—"
    return f"{value:.8g}"


def render_markdown(
    scale_name: str,
    error_names: list[str],
    rows: list[dict[str, object]],
    fitted: dict[str, float | None],
) -> str:
    headers = [scale_name]
    for name in error_names:
        headers.extend([name, f"order({name})"])
    output = [
        "| " + " | ".join(headers) + " |",
        "|" + "|".join("---" for _ in headers) + "|",
    ]
    for row in rows:
        values = [format_number(row[scale_name])]  # type: ignore[arg-type]
        orders = row["orders"]
        assert isinstance(orders, dict)
        for name in error_names:
            values.append(format_number(row[name]))  # type: ignore[arg-type]
            values.append(format_number(orders[name]))  # type: ignore[arg-type]
        output.append("| " + " | ".join(values) + " |")
    output.append("")
    output.append("Fitted orders:")
    for name in error_names:
        output.append(f"- {name}: {format_number(fitted[name])}")
    return "\n".join(output)


def render_csv(
    scale_name: str,
    error_names: list[str],
    rows: list[dict[str, object]],
) -> str:
    from io import StringIO

    stream = StringIO()
    headers = [scale_name]
    for name in error_names:
        headers.extend([name, f"order_{name}"])
    writer = csv.DictWriter(stream, fieldnames=headers, lineterminator="\n")
    writer.writeheader()
    for row in rows:
        orders = row["orders"]
        assert isinstance(orders, dict)
        flat: dict[str, object] = {scale_name: row[scale_name]}
        for name in error_names:
            flat[name] = row[name]
            flat[f"order_{name}"] = orders[name]
        writer.writerow(flat)
    return stream.getvalue().rstrip()


def parse_args(argv: Iterable[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Read positive refinement scales and errors from CSV, then report "
            "pairwise and least-squares fitted convergence orders."
        )
    )
    parser.add_argument("csv_file", type=Path, help="CSV file with a header row")
    parser.add_argument(
        "--scale",
        default="h",
        help="column containing h, dt, or another positive refinement scale (default: h)",
    )
    parser.add_argument(
        "--errors",
        nargs="+",
        help="error columns (default: every column except the scale column)",
    )
    parser.add_argument(
        "--format",
        choices=("markdown", "json", "csv"),
        default="markdown",
        help="output format (default: markdown)",
    )
    return parser.parse_args(argv)


def main(argv: Iterable[str] | None = None) -> int:
    args = parse_args(argv)
    try:
        with args.csv_file.open(newline="", encoding="utf-8") as handle:
            reader = csv.DictReader(handle)
            if not reader.fieldnames:
                raise ValueError("CSV has no header")
            if args.scale not in reader.fieldnames:
                raise ValueError(f"scale column {args.scale!r} is missing")
            error_names = args.errors or [
                name for name in reader.fieldnames if name != args.scale
            ]
            if not error_names:
                raise ValueError("no error columns were selected")
            missing = [name for name in error_names if name not in reader.fieldnames]
            if missing:
                raise ValueError(f"missing error columns: {', '.join(missing)}")

            parsed: list[dict[str, object]] = []
            for row_number, raw in enumerate(reader, start=2):
                scale = positive_float(raw[args.scale], args.scale, row_number)
                row: dict[str, object] = {args.scale: scale, "orders": {}}
                for name in error_names:
                    row[name] = positive_float(raw[name], name, row_number)
                parsed.append(row)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if len(parsed) < 2:
        print("error: at least two data rows are required", file=sys.stderr)
        return 2

    for index, row in enumerate(parsed):
        orders = row["orders"]
        assert isinstance(orders, dict)
        for name in error_names:
            if index == 0:
                orders[name] = None
                continue
            previous = parsed[index - 1]
            scale_ratio = previous[args.scale] / row[args.scale]  # type: ignore[operator]
            error_ratio = previous[name] / row[name]  # type: ignore[operator]
            if scale_ratio == 1.0:
                orders[name] = None
            else:
                orders[name] = math.log(error_ratio) / math.log(scale_ratio)

    scales = [row[args.scale] for row in parsed]
    fitted = {
        name: fitted_slope(
            scales,  # type: ignore[arg-type]
            [row[name] for row in parsed],  # type: ignore[list-item]
        )
        for name in error_names
    }

    if args.format == "json":
        print(
            json.dumps(
                {
                    "scale": args.scale,
                    "errors": error_names,
                    "rows": parsed,
                    "fitted_orders": fitted,
                },
                indent=2,
            )
        )
    elif args.format == "csv":
        print(render_csv(args.scale, error_names, parsed))
    else:
        print(render_markdown(args.scale, error_names, parsed, fitted))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
