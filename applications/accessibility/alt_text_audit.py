"""Flag image records with missing or filename-like alternative text. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return [x.get('src','') for x in data['images'] if not x.get('alt','').strip() or re.fullmatch(r'.+\.(png|jpe?g|gif|webp)',x['alt'].strip(),re.I)]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
