"""Distribute planned activities across travel days in order. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    days=int(data['days']); items=data['activities']; return {f'day_{i+1}':items[i::days] for i in range(days)} if days>0 else (_ for _ in ()).throw(ValueError('days must be positive'))


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
