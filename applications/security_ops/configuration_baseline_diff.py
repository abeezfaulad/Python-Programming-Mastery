"""Compare a system configuration with an approved baseline. Accepts a JSON object on standard input."""

from __future__ import annotations
import hashlib, itertools, json, math, random, re, statistics, urllib.parse, ipaddress
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    base=data['baseline']; current=data['current']; return {'missing':sorted(base.keys()-current.keys()),'unexpected':sorted(current.keys()-base.keys()),'changed':{k:{'expected':base[k],'actual':current[k]} for k in base.keys()&current.keys() if base[k]!=current[k]}}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
