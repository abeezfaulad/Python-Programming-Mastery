"""cryptography education forecast baseline: produce a transparent linear least-squares baseline forecast.""" 
from __future__ import annotations
import json
import math
import re
import statistics
import sys
from collections import Counter, defaultdict, deque


DOMAIN = "cryptography_education"
PROJECT = "forecast_baseline"


def run(data: dict) -> dict:
    """Run the cryptography education forecast baseline analysis on a JSON-compatible mapping."""
    if not isinstance(data, dict):
        raise TypeError("data must be a dictionary")
    values = [float(x) for x in data.get("values", [])]
        horizon = int(data.get("horizon", 1))
        if horizon < 0 or any(not math.isfinite(x) for x in values):
            raise ValueError("horizon must be non-negative and values finite")
        n = len(values)
        if n < 2:
            slope = 0.0
        else:
            xs = list(range(n)); xm = statistics.fmean(xs); ym = statistics.fmean(values)
            denom = sum((x-xm)**2 for x in xs)
            slope = sum((x-xm)*(y-ym) for x,y in zip(xs,values))/denom if denom else 0.0
        intercept = statistics.fmean(values)-slope*(n-1) if n else 0.0
        result = {"slope": slope, "forecast": [intercept+slope*(n+i) for i in range(horizon)], "method": "ordinary_least_squares_trend"}
    return {"domain": DOMAIN, "project": PROJECT, "result": result}


def main() -> None:
    payload = json.load(sys.stdin) if not sys.stdin.isatty() else {}
    print(json.dumps(run(payload), indent=2, default=str))


if __name__ == "__main__":
    main()
