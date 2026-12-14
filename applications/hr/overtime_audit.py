"""Flag employees whose hours exceed a configured weekly limit. Accepts a JSON object on standard input."""

from __future__ import annotations
import hashlib, itertools, json, math, random, re, statistics, urllib.parse, ipaddress
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return [{'employee':x['name'],'hours':float(x['hours']),'excess':float(x['hours'])-float(data.get('limit',40))} for x in data['records'] if float(x['hours'])>float(data.get('limit',40))]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
