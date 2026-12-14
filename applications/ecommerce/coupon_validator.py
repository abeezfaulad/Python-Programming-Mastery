"""Check coupon validity against dates, minimum spend, and usage cap. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    c=data['coupon']; today=date.fromisoformat(data.get('today',date.today().isoformat())); valid=c['start']<=today.isoformat()<=c['end'] and float(data['cart_total'])>=float(c.get('minimum',0)) and int(c.get('used',0))<int(c.get('limit',10**9)); return {'valid':valid,'reason':None if valid else 'date, minimum spend, or usage limit failed'}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
