"""Find a polynomial root in a sign-changing interval by bisection. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    f=lambda x:sum(float(c)*x**(len(data['coefficients'])-i-1) for i,c in enumerate(data['coefficients'])); lo,hi=map(float,data['interval']);
        if f(lo)*f(hi)>0: raise ValueError('interval must bracket a sign change')
        for _ in range(int(data.get('iterations',80))): mid=(lo+hi)/2; lo,hi=(mid,hi) if f(lo)*f(mid)<=0 else (lo,mid)
        return (lo+hi)/2


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
