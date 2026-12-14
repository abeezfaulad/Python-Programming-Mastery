"""electrical engineering rolling trend: calculate a rolling average and direction.""" 
from __future__ import annotations
import json
import math
import re
import statistics
import sys
from collections import Counter, defaultdict, deque


DOMAIN = "electrical_engineering"
PROJECT = "rolling_trend"


def run(data: dict) -> dict:
    """Run the electrical engineering rolling trend analysis on a JSON-compatible mapping."""
    if not isinstance(data, dict):
        raise TypeError("data must be a dictionary")
    values = [float(x) for x in data.get("values", [])]
        window = int(data.get("window", 3))
        if window < 1:
            raise ValueError("window must be positive")
        means = [statistics.fmean(values[i:i+window]) for i in range(max(0, len(values)-window+1))]
        result = {"window": window, "rolling_mean": means, "direction": "rising" if len(means)>1 and means[-1]>means[0] else "falling" if len(means)>1 and means[-1]<means[0] else "stable"}
    return {"domain": DOMAIN, "project": PROJECT, "result": result}


def main() -> None:
    payload = json.load(sys.stdin) if not sys.stdin.isatty() else {}
    print(json.dumps(run(payload), indent=2, default=str))


if __name__ == "__main__":
    main()
