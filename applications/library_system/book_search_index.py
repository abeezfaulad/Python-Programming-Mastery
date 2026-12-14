"""Search a book catalogue by title, author, or subject. Accepts a JSON object on standard input."""

from __future__ import annotations
import hashlib, itertools, json, math, random, re, statistics, urllib.parse, ipaddress
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    q=data['query'].casefold(); return [x for x in data['books'] if q in x['title'].casefold() or q in x['author'].casefold() or any(q in s.casefold() for s in x.get('subjects',[]))]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
