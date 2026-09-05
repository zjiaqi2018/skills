#!/usr/bin/env python3
"""Calculate observed convergence orders from CSV refinement data."""

from __future__ import annotations

import argparse
from collections import Counter
import csv
from io import StringIO
import json
import math
from pathlib import Path
import sys
from typing import Iterable


def positive_float(value: str | None, label: str, row_number: int) -> float:
    try:
        result = float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(
            f"row {row_number}: {label!r} is missing or not numeric"
        ) from exc
    if not math.isfinite(result) or result <= 0.0:
        raise ValueError(f"row {row_number}: {label!r} must be positive and finite")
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


def linear_fit(scales: list[float], errors: list[float]) -> tuple[float, float | None]:
    x = [math.log(value) for value in scales]
    y = [math.log(value) for value in errors]
    x_mean = math.fsum(x) / len(x)
    y_mean = math.fsum(y) / len(y)
    centered_x = [value - x_mean for value in x]
    centered_y = [value - y_mean for value in y]
    denominator = math.fsum(value * value for value in centered_x)
    if denominator <= 0.0 or not math.isfinite(denominator):
        raise ValueError("refinement scales do not support a finite fitted slope")
    slope = math.fsum(xv * yv for xv, yv in zip(centered_x, centered_y)) / denominator
    fitted_y = [y_mean + slope * xv for xv in centered_x]
    residual_sum = math.fsum(
        (actual - fitted) ** 2 for actual, fitted in zip(y, fitted_y)
    )
    total_sum = math.fsum(value * value for value in centered_y)
    if total_sum == 0.0:
        r_squared = 1.0 if residual_sum == 0.0 else None
    else:
        r_squared = min(1.0, max(0.0, 1.0 - residual_sum / total_sum))
    return slope, r_squared


def format_number(value: float | None) -> str:
    if value is None:
        return "—"
    return f"{value:.8g}"


def render_markdown(
    scale_name: str,
    scale_direction: str,
    error_names: list[str],
    rows: list[dict[str, object]],
    fitted: dict[str, float],
    r_squared: dict[str, float | None],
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
    output.extend(["", f"Scale direction: {scale_direction}", "", "Fitted orders:"])
    for name in error_names:
        output.append(
            f"- {name}: {format_number(fitted[name])} "
            f"(R²={format_number(r_squared[name])})"
        )
    return "\n".join(output)


def render_csv(
    scale_name: str,
    error_names: list[str],
    rows: list[dict[str, object]],
) -> str:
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
            "Read strictly monotone positive refinement scales and positive errors "
            "from CSV, then report pairwise orders and log-log fitted orders."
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
        with args.csv_file.open(newline="", encoding="utf-8-sig") as handle:
            reader = csv.DictReader(handle)
            fieldnames = validate_header(reader.fieldnames)
            if args.scale not in fieldnames:
                raise ValueError(f"scale column {args.scale!r} is missing")
            error_names = args.errors or [
                name for name in fieldnames if name != args.scale
            ]
            if not error_names:
                raise ValueError("no error columns were selected")
            if len(set(error_names)) != len(error_names):
                raise ValueError("error columns must be unique")
            if args.scale in error_names:
                raise ValueError("the scale column cannot also be an error column")
            if args.scale == "orders" or "orders" in error_names:
                raise ValueError("'orders' is reserved for pairwise-order output")
            missing = [name for name in error_names if name not in fieldnames]
            if missing:
                raise ValueError(f"missing error columns: {', '.join(missing)}")

            scales: list[float] = []
            errors = {name: [] for name in error_names}
            for row_number, raw in enumerate(reader, start=2):
                if None in raw:
                    raise ValueError(f"row {row_number}: too many CSV fields")
                scales.append(
                    positive_float(raw.get(args.scale), args.scale, row_number)
                )
                for name in error_names:
                    errors[name].append(positive_float(raw.get(name), name, row_number))
    except (OSError, csv.Error, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if len(scales) < 2:
        print("error: at least two data rows are required", file=sys.stderr)
        return 2

    strictly_decreasing = all(
        current < previous for previous, current in zip(scales, scales[1:])
    )
    strictly_increasing = all(
        current > previous for previous, current in zip(scales, scales[1:])
    )
    if not (strictly_decreasing or strictly_increasing):
        print(
            "error: refinement scales must be strictly monotone and distinct",
            file=sys.stderr,
        )
        return 2
    scale_direction = "decreasing" if strictly_decreasing else "increasing"

    pairwise = {name: [None] for name in error_names}
    for index in range(1, len(scales)):
        log_scale_change = math.log(scales[index - 1]) - math.log(scales[index])
        if log_scale_change == 0.0:
            print(
                "error: adjacent scales are indistinguishable in logarithmic precision",
                file=sys.stderr,
            )
            return 2
        for name in error_names:
            log_error_change = math.log(errors[name][index - 1]) - math.log(
                errors[name][index]
            )
            pairwise[name].append(log_error_change / log_scale_change)

    rows: list[dict[str, object]] = []
    for index, scale in enumerate(scales):
        row: dict[str, object] = {
            args.scale: scale,
            "orders": {name: pairwise[name][index] for name in error_names},
        }
        row.update({name: errors[name][index] for name in error_names})
        rows.append(row)

    try:
        fits = {name: linear_fit(scales, errors[name]) for name in error_names}
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    fitted_orders = {name: fits[name][0] for name in error_names}
    fit_r_squared = {name: fits[name][1] for name in error_names}

    if args.format == "json":
        print(
            json.dumps(
                {
                    "scale": args.scale,
                    "scale_direction": scale_direction,
                    "errors": error_names,
                    "rows": rows,
                    "fitted_orders": fitted_orders,
                    "fit_r_squared": fit_r_squared,
                },
                indent=2,
                allow_nan=False,
            )
        )
    elif args.format == "csv":
        print(render_csv(args.scale, error_names, rows))
    else:
        print(
            render_markdown(
                args.scale,
                scale_direction,
                error_names,
                rows,
                fitted_orders,
                fit_r_squared,
            )
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
