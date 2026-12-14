"""Deduplicate telemetry events by an explicit event identifier, preserving first occurrence. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    seen=set(); out=[]
        for x in data['events']:
            if x['id'] not in seen: seen.add(x['id']); out.append(x)
        return out


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
