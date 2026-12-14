"""cryptography education threshold audit: classify observations against an operational threshold.""" 
from __future__ import annotations
import json
import math
import re
import statistics
import sys
from collections import Counter, defaultdict, deque


DOMAIN = "cryptography_education"
PROJECT = "threshold_audit"


def run(data: dict) -> dict:
    """Run the cryptography education threshold audit analysis on a JSON-compatible mapping."""
    if not isinstance(data, dict):
        raise TypeError("data must be a dictionary")
    values = [float(x) for x in data.get("values", [])]
        threshold = float(data.get("threshold", 0))
        result = {"threshold": threshold, "below": [x for x in values if x < threshold], "at_or_above": [x for x in values if x >= threshold], "breaches": sum(x < threshold for x in values)}
    return {"domain": DOMAIN, "project": PROJECT, "result": result}


def main() -> None:
    payload = json.load(sys.stdin) if not sys.stdin.isatty() else {}
    print(json.dumps(run(payload), indent=2, default=str))


if __name__ == "__main__":
    main()
