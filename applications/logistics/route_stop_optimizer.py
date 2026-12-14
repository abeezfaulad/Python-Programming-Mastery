"""Order route stops by nearest-neighbor distance from a starting point. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    remaining=list(data['stops']); current=data['start']; ordered=[]
        while remaining:
            nxt=min(remaining,key=lambda p:math.dist(current,p['coordinate'])); ordered.append(nxt); current=nxt['coordinate']; remaining.remove(nxt)
        return ordered


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
