"""Validate ISBN-10 check digits including X. Accepts a JSON object on standard input."""

from __future__ import annotations
import hashlib, itertools, json, math, random, re, statistics, urllib.parse, ipaddress
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    s=data['isbn'].replace('-','').replace(' ','').upper(); return len(s)==10 and sum((10-i)*(10 if c=='X' else int(c)) for i,c in enumerate(s) if c.isdigit() or c=='X')%11==0


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
