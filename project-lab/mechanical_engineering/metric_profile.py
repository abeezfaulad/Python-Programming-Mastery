"""mechanical engineering metric profile: summarize numeric measurements.""" 
from __future__ import annotations
import json
import math
import re
import statistics
import sys
from collections import Counter, defaultdict, deque


DOMAIN = "mechanical_engineering"
PROJECT = "metric_profile"


def run(data: dict) -> dict:
    """Run the mechanical engineering metric profile analysis on a JSON-compatible mapping."""
    if not isinstance(data, dict):
        raise TypeError("data must be a dictionary")
    values = [float(x) for x in data.get("values", [])]
        if any(not math.isfinite(x) for x in values):
            raise ValueError("values must be finite numbers")
        ordered = sorted(values)
        result = {"count": len(ordered), "total": sum(ordered), "mean": statistics.fmean(ordered) if ordered else None, "minimum": min(ordered) if ordered else None, "maximum": max(ordered) if ordered else None}
    return {"domain": DOMAIN, "project": PROJECT, "result": result}


def main() -> None:
    payload = json.load(sys.stdin) if not sys.stdin.isatty() else {}
    print(json.dumps(run(payload), indent=2, default=str))


if __name__ == "__main__":
    main()
