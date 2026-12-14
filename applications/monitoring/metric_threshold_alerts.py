"""Generate alerts for metrics outside configured inclusive ranges. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return [{'metric':k,'value':v,'alert':float(v)<float(data['thresholds'][k][0]) or float(v)>float(data['thresholds'][k][1])} for k,v in data['metrics'].items() if k in data['thresholds']]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
