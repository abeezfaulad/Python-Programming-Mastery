"""Check whether an order is inside its return window. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    ordered=date.fromisoformat(data['order_date']); today=date.fromisoformat(data.get('today',date.today().isoformat())); days=(today-ordered).days; window=int(data.get('return_days',30)); return {'eligible':0<=days<=window,'days_since_order':days,'days_remaining':max(0,window-days)}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
