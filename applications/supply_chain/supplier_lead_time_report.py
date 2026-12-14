"""Summarize supplier lead times from purchase records. Accepts a JSON object on standard input."""

from __future__ import annotations
import hashlib, itertools, json, math, random, re, statistics, urllib.parse, ipaddress
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    groups=defaultdict(list)
        for x in data['orders']: groups[x['supplier']].append(float(x['lead_days']))
        return {k:{'average_days':statistics.mean(v),'max_days':max(v)} for k,v in groups.items()}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
