"""Assign volunteers to shifts while respecting requested capacity. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    slots=data['shifts']; volunteers=deque(data['volunteers']); return [{'shift':s['name'],'volunteers':[volunteers.popleft() for _ in range(min(int(s['capacity']),len(volunteers)))]} for s in slots]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
