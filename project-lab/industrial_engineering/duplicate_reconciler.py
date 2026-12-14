"""industrial engineering duplicate reconciler: identify duplicate business identifiers without discarding source rows.""" 
from __future__ import annotations
import json
import math
import re
import statistics
import sys
from collections import Counter, defaultdict, deque


DOMAIN = "industrial_engineering"
PROJECT = "duplicate_reconciler"


def run(data: dict) -> dict:
    """Run the industrial engineering duplicate reconciler analysis on a JSON-compatible mapping."""
    if not isinstance(data, dict):
        raise TypeError("data must be a dictionary")
    records = data.get("records", [])
        key = str(data.get("key", "id"))
        seen = {}
        duplicates = []
        for index, row in enumerate(records):
            value = row.get(key) if isinstance(row, dict) else None
            if value in seen:
                duplicates.append({"value": value, "first_index": seen[value], "duplicate_index": index})
            else:
                seen[value] = index
        result = {"unique": len(seen), "duplicates": duplicates}
    return {"domain": DOMAIN, "project": PROJECT, "result": result}


def main() -> None:
    payload = json.load(sys.stdin) if not sys.stdin.isatty() else {}
    print(json.dumps(run(payload), indent=2, default=str))


if __name__ == "__main__":
    main()
