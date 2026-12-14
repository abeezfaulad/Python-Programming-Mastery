"""industrial engineering record validator: domain-specific analysis utility."""
from __future__ import annotations
import json
import math
import re
import statistics
import sys
from collections import Counter, defaultdict, deque

DOMAIN = "industrial_engineering"
PROJECT = "record_validator"


def run(data: dict) -> dict:
    """Run this project's focused analysis."""
    if not isinstance(data, dict):
        raise TypeError("data must be a dictionary")
    records = data.get('records', [])
    required = tuple(data.get('required_fields', ['id']))
    invalid = []
    for i, row in enumerate(records):
        missing = [key for key in required if not isinstance(row, dict) or key not in row or row[key] in (None, '')]
        if missing:
            invalid.append({'index': i, 'missing': missing})
    result = {'records': len(records), 'valid': len(records)-len(invalid), 'invalid': invalid}
    return {"domain": DOMAIN, "project": PROJECT, "result": result}


def main() -> None:
    payload = json.load(sys.stdin) if not sys.stdin.isatty() else {}
    print(json.dumps(run(payload), indent=2, default=str))


if __name__ == "__main__":
    main()
