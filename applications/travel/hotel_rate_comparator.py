"""Compare hotel offers by total stay cost including fees. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    nights=int(data['nights']); return sorted([{'hotel':x['name'],'total':round(nights*float(x['nightly_rate'])+float(x.get('fees',0)),2)} for x in data['offers']],key=lambda x:x['total'])


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
