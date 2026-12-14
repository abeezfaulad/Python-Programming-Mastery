"""Summarize soil sample pH and nutrient measurements. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the soil sample summary workflow."""
    keys=['ph','nitrogen','phosphorus','potassium']; return {k:{'mean':statistics.mean(float(x[k]) for x in data['samples']),'min':min(float(x[k]) for x in data['samples']),'max':max(float(x[k]) for x in data['samples'])} for k in keys if data['samples']}


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
