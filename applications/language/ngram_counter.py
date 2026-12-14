"""Count word n-grams in a text sample. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    words=re.findall(r'\b\w+\b',data['text'].lower()); n=max(1,int(data.get('n',2))); return Counter(tuple(words[i:i+n]) for i in range(max(0,len(words)-n+1))).most_common(int(data.get('limit',20)))


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
