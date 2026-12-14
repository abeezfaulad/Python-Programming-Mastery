"""electrical engineering frequency audit: count categorical observations and rank common values.""" 
from __future__ import annotations
import json
import math
import re
import statistics
import sys
from collections import Counter, defaultdict, deque


DOMAIN = "electrical_engineering"
PROJECT = "frequency_audit"


def run(data: dict) -> dict:
    """Run the electrical engineering frequency audit analysis on a JSON-compatible mapping."""
    if not isinstance(data, dict):
        raise TypeError("data must be a dictionary")
    items = [str(x) for x in data.get("items", [])]
        counts = Counter(items)
        result = {"distinct": len(counts), "counts": dict(sorted(counts.items())), "most_common": counts.most_common(5)}
    return {"domain": DOMAIN, "project": PROJECT, "result": result}


def main() -> None:
    payload = json.load(sys.stdin) if not sys.stdin.isatty() else {}
    print(json.dumps(run(payload), indent=2, default=str))


if __name__ == "__main__":
    main()
