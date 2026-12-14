"""Compare latest metrics with previous values using absolute and percentage deltas. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return {k:{'delta':float(v)-float(data['previous'][k]),'percent':100*(float(v)-float(data['previous'][k]))/float(data['previous'][k]) if float(data['previous'][k]) else None} for k,v in data['current'].items() if k in data['previous']}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
