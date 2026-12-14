"""Find missing required fields in submitted forms. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return [{'record':i,'missing':[k for k in data['required'] if x.get(k) in (None,'')]} for i,x in enumerate(data['records'],1) if any(x.get(k) in (None,'') for k in data['required'])]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
