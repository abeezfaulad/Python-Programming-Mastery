"""Calculate resolution durations from opened and closed timestamps. Accepts a JSON object on standard input."""

from __future__ import annotations
import hashlib, itertools, json, math, random, re, statistics, urllib.parse, ipaddress
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return [{'id':x['id'],'hours':(datetime.fromisoformat(x['closed'])-datetime.fromisoformat(x['opened'])).total_seconds()/3600} for x in data['tickets'] if x.get('closed')]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
