"""Calculate the number of k-combinations from n items. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    n=int(data['n']); k=int(data['k']); return math.comb(n,k) if 0<=k<=n else (_ for _ in ()).throw(ValueError('require 0 <= k <= n'))


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
