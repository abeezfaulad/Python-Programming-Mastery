"""electrical engineering allocation solver: allocate a finite budget proportionally using largest remainders.""" 
from __future__ import annotations
import json
import math
import re
import statistics
import sys
from collections import Counter, defaultdict, deque


DOMAIN = "electrical_engineering"
PROJECT = "allocation_solver"


def run(data: dict) -> dict:
    """Run the electrical engineering allocation solver analysis on a JSON-compatible mapping."""
    if not isinstance(data, dict):
        raise TypeError("data must be a dictionary")
    weights = [float(x) for x in data.get("weights", [])]
        budget = int(data.get("budget", 0))
        if budget < 0 or any(x < 0 or not math.isfinite(x) for x in weights):
            raise ValueError("budget and weights must be non-negative and finite")
        total = sum(weights)
        exact = [budget*x/total for x in weights] if total else [0.0]*len(weights)
        allocated = [math.floor(x) for x in exact]
        for i in sorted(range(len(exact)), key=lambda j: exact[j]-allocated[j], reverse=True)[:budget-sum(allocated)]:
            allocated[i] += 1
        result = {"allocation": allocated, "allocated_total": sum(allocated), "unallocated": budget-sum(allocated)}
    return {"domain": DOMAIN, "project": PROJECT, "result": result}


def main() -> None:
    payload = json.load(sys.stdin) if not sys.stdin.isatty() else {}
    print(json.dumps(run(payload), indent=2, default=str))


if __name__ == "__main__":
    main()
