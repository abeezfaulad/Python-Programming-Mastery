"""Split rent proportionally by room area. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    rooms=data['rooms']; total=sum(float(x['area']) for x in rooms); rent=float(data['rent']); return {x['person']:round(rent*float(x['area'])/total,2) for x in rooms} if total else {}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
