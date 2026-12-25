"""Record merge by identifier for employee attendance records.

Reads JSON records from stdin and prints a JSON report.
Run: python domain-projects/employee_attendance/merge_by_identifier.py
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
    """Run the record merge by identifier report."""
    if not isinstance(records, list):
        raise TypeError("records must be a list")
    if any(not isinstance(row, Mapping) for row in records):
        raise TypeError("each record must be a mapping")
    rows = [dict(row) for row in records]
    updates = options.get("updates", [])
    if not isinstance(updates, list):
        raise ValueError("updates must be a list")
    merged = {str(row.get(KEY)): dict(row) for row in rows}
    for update in updates:
        if not isinstance(update, dict) or KEY not in update:
            raise ValueError("each update must contain the identifier")
        merged.setdefault(str(update[KEY]), {}).update(update)
    return list(merged.values())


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
