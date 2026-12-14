"""Check whether a member can borrow another item under policy limits. Accepts a JSON object on standard input."""

from __future__ import annotations
import hashlib, itertools, json, math, random, re, statistics, urllib.parse, ipaddress
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    active=int(data['active_loans']); limit=int(data.get('limit',5)); return {'eligible':bool(data.get('active_member',True)) and active<limit,'remaining_slots':max(0,limit-active)}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
