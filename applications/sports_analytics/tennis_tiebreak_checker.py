"""Determine whether a tennis tiebreak score satisfies a configurable win rule. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    a,b=map(int,data['score']); need=int(data.get('target',7)); lead=int(data.get('lead',2)); return {'winner':'A' if a>=need and a-b>=lead else 'B' if b>=need and b-a>=lead else None,'complete':(a>=need and a-b>=lead) or (b>=need and b-a>=lead)}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
