"""Calculate user drop-off counts and percentages between funnel steps. Accepts a JSON object on standard input."""

from __future__ import annotations
import hashlib, itertools, json, math, random, re, statistics, urllib.parse, ipaddress
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    v=list(map(int,data['counts'])); return [{'from':v[i],'to':v[i+1],'dropoff':v[i]-v[i+1],'dropoff_percent':100*(v[i]-v[i+1])/v[i] if v[i] else 0} for i in range(len(v)-1)]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
