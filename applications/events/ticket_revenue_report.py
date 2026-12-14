"""Calculate gross ticket revenue by ticket class. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    totals=defaultdict(float)
        for x in data['sales']: totals[x['type']]+=int(x['quantity'])*float(x['price'])
        return {'by_type':dict(totals),'gross':sum(totals.values())}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
