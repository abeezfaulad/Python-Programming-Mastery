"""Summarize event responses and attendance capacity. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    counts=Counter(x['response'] for x in data['responses']); return {'accepted':counts['yes'],'declined':counts['no'],'pending':counts['pending'],'capacity_remaining':max(0,int(data['capacity'])-counts['yes'])}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
