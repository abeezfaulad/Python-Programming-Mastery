"""electrical engineering record validator: validate required fields and report invalid records.""" 
from __future__ import annotations
import json
import math
import re
import statistics
import sys
from collections import Counter, defaultdict, deque


DOMAIN = "electrical_engineering"
PROJECT = "record_validator"


def run(data: dict) -> dict:
    """Run the electrical engineering record validator analysis on a JSON-compatible mapping."""
    if not isinstance(data, dict):
        raise TypeError("data must be a dictionary")
    records = data.get("records", [])
        required = tuple(data.get("required_fields", ["id"]))
        invalid = [{"index": i, "missing": [key for key in required if key not in row or row[key] in (None, "")]} for i, row in enumerate(records) if not isinstance(row, dict) or any(key not in row or row[key] in (None, "") for key in required)]
        result = {"records": len(records), "valid": len(records)-len(invalid), "invalid": invalid}
    return {"domain": DOMAIN, "project": PROJECT, "result": result}


def main() -> None:
    payload = json.load(sys.stdin) if not sys.stdin.isatty() else {}
    print(json.dumps(run(payload), indent=2, default=str))


if __name__ == "__main__":
    main()
