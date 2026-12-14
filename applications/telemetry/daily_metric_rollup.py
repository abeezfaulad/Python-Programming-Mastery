"""Aggregate timestamped metric values by calendar date. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    groups=defaultdict(list)
        for x in data['points']: groups[datetime.fromisoformat(x['timestamp']).date().isoformat()].append(float(x['value']))
        return {k:{'count':len(v),'sum':sum(v),'mean':statistics.mean(v)} for k,v in sorted(groups.items())}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
