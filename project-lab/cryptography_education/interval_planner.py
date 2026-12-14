"""cryptography education interval planner: merge overlapping time or numeric intervals.""" 
from __future__ import annotations
import json
import math
import re
import statistics
import sys
from collections import Counter, defaultdict, deque


DOMAIN = "cryptography_education"
PROJECT = "interval_planner"


def run(data: dict) -> dict:
    """Run the cryptography education interval planner analysis on a JSON-compatible mapping."""
    if not isinstance(data, dict):
        raise TypeError("data must be a dictionary")
    intervals = sorted((float(a), float(b)) for a, b in data.get("intervals", []))
        if any(a > b for a, b in intervals):
            raise ValueError("interval start must not exceed end")
        merged = []
        for start, end in intervals:
            if merged and start <= merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], end)
            else:
                merged.append([start, end])
        result = {"merged": merged, "covered_span": sum(b-a for a,b in merged)}
    return {"domain": DOMAIN, "project": PROJECT, "result": result}


def main() -> None:
    payload = json.load(sys.stdin) if not sys.stdin.isatty() else {}
    print(json.dumps(run(payload), indent=2, default=str))


if __name__ == "__main__":
    main()
