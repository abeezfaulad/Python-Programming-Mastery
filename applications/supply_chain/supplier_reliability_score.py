"""Calculate on-time and complete supplier delivery percentages. Accepts a JSON object on standard input."""

from __future__ import annotations
import hashlib, itertools, json, math, random, re, statistics, urllib.parse, ipaddress
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    rows=data['deliveries']; return {'on_time_percent':100*sum(bool(x['on_time']) for x in rows)/len(rows) if rows else 100,'complete_percent':100*sum(bool(x['complete']) for x in rows)/len(rows) if rows else 100}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
