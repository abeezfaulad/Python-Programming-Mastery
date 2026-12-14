"""Check whether reservations exceed seating capacity by time slot. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    groups=Counter(x['slot'] for x in data['reservations']); return [{'slot':k,'booked':v,'capacity':int(data['capacity']),'overbooked':v>int(data['capacity'])} for k,v in groups.items()]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
