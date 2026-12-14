"""Create stable BibTeX keys from author, year, and title. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return [re.sub(r'[^A-Za-z0-9]','',x['author'].split()[-1])+str(x['year'])+''.join(w for w in re.findall(r'\w+',x['title'])[:2]) for x in data['references']]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
