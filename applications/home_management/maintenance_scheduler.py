"""Calculate next maintenance dates from configured intervals. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    start=date.fromisoformat(data.get('today',date.today().isoformat())); return [{'asset':x['asset'],'next_due':(start+timedelta(days=int(x['interval_days']))).isoformat()} for x in data['assets']]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
