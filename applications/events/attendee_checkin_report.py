"""Compare invited attendees with check-in records. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    invited=set(data['invited']); checked=set(data['checked_in']); return {'checked_in':sorted(invited&checked),'not_arrived':sorted(invited-checked),'unexpected':sorted(checked-invited)}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
