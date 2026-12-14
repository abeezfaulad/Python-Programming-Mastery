"""Split a household utility bill equally or by usage shares. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    amount=float(data['amount']); shares=data.get('shares'); return {k:round(amount*float(v)/sum(map(float,shares.values())),2) for k,v in shares.items()} if shares else {p:round(amount/len(data['people']),2) for p in data['people']}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
