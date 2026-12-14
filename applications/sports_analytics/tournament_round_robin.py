"""Generate each unique pair of teams for a round-robin tournament. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    teams=list(data['teams']); return [{'match':i+1,'home':teams[a],'away':teams[b]} for i,(a,b) in enumerate(itertools.combinations(range(len(teams)),2))]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
