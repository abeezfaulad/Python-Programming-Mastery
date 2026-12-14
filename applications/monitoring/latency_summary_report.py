"""Summarize latency observations with median and tail values. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    v=list(map(float,data['latencies'])); return {'count':len(v),'mean':statistics.mean(v) if v else None,'median':statistics.median(v) if v else None,'p95':sorted(v)[math.ceil(.95*len(v))-1] if v else None,'max':max(v) if v else None}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
