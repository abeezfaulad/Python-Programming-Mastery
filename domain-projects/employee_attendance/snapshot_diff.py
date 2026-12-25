"""Snapshot comparison for employee attendance records.

Reads JSON records from stdin and prints a JSON report.
Run: python domain-projects/employee_attendance/snapshot_diff.py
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
    """Run the snapshot comparison report."""
    if not isinstance(records, list):
        raise TypeError("records must be a list")
    if any(not isinstance(row, Mapping) for row in records):
        raise TypeError("each record must be a mapping")
    rows = [dict(row) for row in records]
    before = {str(row.get(KEY)): row for row in rows}
    after_rows = options.get("after", [])
    if not isinstance(after_rows, list):
        raise ValueError("after must be a list")
    after = {str(row.get(KEY)): row for row in after_rows}
    return {
        "added": sorted(after.keys() - before.keys()),
        "removed": sorted(before.keys() - after.keys()),
        "changed": sorted(
            key for key in before.keys() & after.keys() if before[key] != after[key]
        ),
    }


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
