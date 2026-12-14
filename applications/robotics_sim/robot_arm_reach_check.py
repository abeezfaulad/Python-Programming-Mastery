"""Check whether a target lies within a planar arm's maximum reach. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    distance=math.hypot(float(data['x']),float(data['y'])); reach=sum(map(float,data['link_lengths'])); return {'distance':distance,'reachable':distance<=reach}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
