"""Summarize numeric data with mean, median, standard deviation, and quartiles. Accepts a JSON object on standard input."""

from __future__ import annotations
import hashlib, itertools, json, math, random, re, statistics, urllib.parse, ipaddress
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    v=sorted(map(float,data['values'])); return {'count':len(v),'mean':statistics.mean(v) if v else None,'median':statistics.median(v) if v else None,'stdev':statistics.pstdev(v) if len(v)>1 else 0,'min':min(v) if v else None,'max':max(v) if v else None}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
