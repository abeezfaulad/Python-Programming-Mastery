"""Summarize greenhouse temperature readings against configured bounds. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    v=list(map(float,data['temperatures'])); lo,hi=map(float,data['range']); return {'minimum':min(v) if v else None,'maximum':max(v) if v else None,'outside_range':sum(x<lo or x>hi for x in v)}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
