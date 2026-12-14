"""Summarize planned and actual travel spend by category. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    cats=defaultdict(float)
        for x in data['expenses']: cats[x['category']]+=float(x['amount'])
        return {'actual_by_category':dict(cats),'total_actual':sum(cats.values()),'budget_remaining':float(data['budget'])-sum(cats.values())}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
