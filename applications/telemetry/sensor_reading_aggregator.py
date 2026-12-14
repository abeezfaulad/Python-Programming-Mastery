"""Aggregate sensor readings by device identifier. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    groups=defaultdict(list)
        for x in data['readings']: groups[x['device']].append(float(x['value']))
        return {k:{'count':len(v),'mean':statistics.mean(v),'min':min(v),'max':max(v)} for k,v in groups.items()}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
