"""Classify measured soil pH against a user-supplied acceptable interval. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    lo,hi=map(float,data['acceptable_range']); return [{'sample':x['id'],'ph':float(x['ph']),'within_range':lo<=float(x['ph'])<=hi} for x in data['samples']]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
