"""Find gaps between sequential timestamped telemetry readings. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    ts=sorted(datetime.fromisoformat(x) for x in data['timestamps']); limit=float(data['max_gap_seconds']); return [{'from':a.isoformat(),'to':b.isoformat(),'seconds':(b-a).total_seconds()} for a,b in zip(ts,ts[1:]) if (b-a).total_seconds()>limit]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
