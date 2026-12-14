"""Find heartbeat intervals that exceed a maximum allowed gap. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    times=sorted(datetime.fromisoformat(x) for x in data['timestamps']); limit=float(data['max_gap_seconds']); return [{'start':a.isoformat(),'end':b.isoformat(),'gap_seconds':(b-a).total_seconds()} for a,b in zip(times,times[1:]) if (b-a).total_seconds()>limit]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
