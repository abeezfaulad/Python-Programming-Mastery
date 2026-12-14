"""Render a simple textual occupancy grid from dimensions and blocked cells. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    blocked={tuple(x) for x in data['blocked']}; return [''.join('#' if (r,c) in blocked else '.' for c in range(int(data['cols']))) for r in range(int(data['rows']))]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
