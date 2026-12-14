"""Approximate a definite integral from equally spaced samples. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    y=list(map(float,data['values'])); h=float(data['step']); return h*(y[0]/2+sum(y[1:-1])+y[-1]/2) if len(y)>=2 else 0.0


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
