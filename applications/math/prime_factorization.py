"""Return prime factors with multiplicity for an integer. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    n=abs(int(data['number'])); factors=[]; d=2
        while d*d<=n:
            while n%d==0: factors.append(d); n//=d
            d+=1 if d==2 else 2
        if n>1: factors.append(n)
        return factors


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
