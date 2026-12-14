"""Detect overlapping sessions in an event schedule. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    items=sorted(data['sessions'],key=lambda x:x['start']); return [{'first':a['title'],'second':b['title']} for i,a in enumerate(items) for b in items[i+1:] if b['start']<a['end']]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
