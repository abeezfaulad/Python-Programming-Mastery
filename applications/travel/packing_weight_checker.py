"""Calculate total packed weight and compare it with a baggage allowance. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    total=sum(float(x['weight']) for x in data['items']); limit=float(data['allowance']); return {'total':total,'allowance':limit,'remaining':limit-total,'over_limit':total>limit}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
