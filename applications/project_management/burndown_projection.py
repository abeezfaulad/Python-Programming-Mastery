"""Project remaining work linearly from current burn rate. Accepts a JSON object on standard input."""

from __future__ import annotations
import hashlib, itertools, json, math, random, re, statistics, urllib.parse, ipaddress
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    remaining=float(data['remaining_points']); rate=float(data['points_per_day']); return {'days_remaining':remaining/rate if rate>0 else None,'projected_finish_days':math.ceil(remaining/rate) if rate>0 else None}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
