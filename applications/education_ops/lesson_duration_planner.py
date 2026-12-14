"""Allocate a lesson duration across activities by weight. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    items=data['activities']; total=int(data['minutes']); den=sum(float(x.get('weight',1)) for x in items); return [{'activity':x['name'],'minutes':round(total*float(x.get('weight',1))/den) if den else 0} for x in items]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
