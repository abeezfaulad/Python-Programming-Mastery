"""Rank players by a weighted set of supplied performance metrics. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    w=data['weights']; return sorted([{'player':p['name'],'score':sum(float(p[k])*float(v) for k,v in w.items())} for p in data['players']],key=lambda x:x['score'],reverse=True)


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
