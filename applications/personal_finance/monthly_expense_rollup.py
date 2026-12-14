"""Aggregate expenses by month and category. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    groups=defaultdict(float)
        for x in data['expenses']: groups[(x['date'][:7],x['category'])]+=float(x['amount'])
        return [{'month':k[0],'category':k[1],'total':v} for k,v in sorted(groups.items())]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
