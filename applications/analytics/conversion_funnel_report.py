"""Calculate step-to-step conversion rates for a funnel. Accepts a JSON object on standard input."""

from __future__ import annotations
import hashlib, itertools, json, math, random, re, statistics, urllib.parse, ipaddress
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    counts=list(map(int,data['steps'])); return [{'step':i,'count':n,'conversion_percent':100*n/counts[i-1] if i and counts[i-1] else 100.0} for i,n in enumerate(counts)]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
