"""Interquartile outlier detection for employee attendance records.

Reads JSON records from stdin and prints a JSON report.
Run: python domain-projects/employee_attendance/iqr_outliers.py
"""

from __future__ import annotations

import json
import math
import sys
from collections.abc import Mapping
from typing import Any

DOMAIN = "Employee attendance"
KEY, VALUE, GROUP = "employee_id", "hours", "department"
DATE, STATUS, TEXT = "work_date", "attendance_status", "employee_name"


def number(row: Mapping[str, Any], field: str, default: float | None = None) -> float:
    """Return a finite numeric field, rejecting booleans and malformed values."""
    value = row.get(field)
    if value is None and default is not None:
        return default
    if isinstance(value, bool):
        raise ValueError(f"{field} must be numeric, not boolean")
    try:
        result = float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{field} must be numeric") from exc
    if not math.isfinite(result):
        raise ValueError(f"{field} must be finite")
    return result


def run(records: list[Mapping[str, Any]], **options: Any) -> Any:
    """Run the interquartile outlier detection report."""
    if not isinstance(records, list):
        raise TypeError("records must be a list")
    if any(not isinstance(row, Mapping) for row in records):
        raise TypeError("each record must be a mapping")
    rows = [dict(row) for row in records]
    values = sorted(
        (number(row, VALUE), i)
        for i, row in enumerate(rows)
        if row.get(VALUE) is not None
    )
    if len(values) < 4:
        return []
    nums = [item[0] for item in values]

    def median(seq):
        n = len(seq)
        mid = n // 2
        return seq[mid] if n % 2 else (seq[mid - 1] + seq[mid]) / 2

    lower = median(nums[: len(nums) // 2])
    upper = median(nums[(len(nums) + 1) // 2 :])
    spread = upper - lower
    low, high = lower - 1.5 * spread, upper + 1.5 * spread
    return [
        {"row": i, "value": value} for value, i in values if value < low or value > high
    ]


def main() -> int:
    """Read JSON from stdin and print a JSON result."""
    try:
        payload = json.load(sys.stdin)
        if isinstance(payload, dict):
            records = payload.get("records", [])
            options = {k: v for k, v in payload.items() if k != "records"}
        else:
            records, options = payload, {}
        print(
            json.dumps(
                run(records, **options), ensure_ascii=False, default=str, sort_keys=True
            )
        )
        return 0
    except (TypeError, ValueError, KeyError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
