"""Build a word-to-document index from named text documents. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    index=defaultdict(set)
        for name,text in data['documents'].items():
            for word in set(re.findall(r'\b\w+\b',text.lower())): index[word].add(name)
        return {k:sorted(v) for k,v in sorted(index.items())}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
