"""Smooth sensor readings with a trailing moving average. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    v=list(map(float,data['readings'])); w=max(1,int(data.get('window',3))); return [statistics.mean(v[max(0,i-w+1):i+1]) for i in range(len(v))]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
