"""Calculate caption coverage across media items. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    items=data['media']; covered=sum(bool(x.get('captions')) for x in items); return {'covered':covered,'total':len(items),'percent':100*covered/len(items) if items else 100.0}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
