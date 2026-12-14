"""Flag travel documents expiring before a planned return date. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    end=date.fromisoformat(data['return_date']); return [{'document':x['name'],'expires':x['expiry'],'valid_for_trip':date.fromisoformat(x['expiry'])>=end} for x in data['documents']]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
