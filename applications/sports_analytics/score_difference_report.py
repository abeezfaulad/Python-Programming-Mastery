"""Summarize team score differences from match records. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    diff=defaultdict(int)
        for m in data['matches']: diff[m['team']]+=int(m['for'])-int(m['against'])
        return dict(sorted(diff.items(),key=lambda x:x[1],reverse=True))


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
