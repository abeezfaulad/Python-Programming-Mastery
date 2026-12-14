"""Count nights and days between travel dates. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    a=date.fromisoformat(data['departure']); b=date.fromisoformat(data['return']); nights=(b-a).days; return {'nights':nights,'calendar_days':nights+1 if nights>=0 else 0}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
