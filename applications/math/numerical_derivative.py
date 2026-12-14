"""Estimate a derivative with a central finite difference. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    f=lambda x:sum(float(c)*x**(len(data['coefficients'])-i-1) for i,c in enumerate(data['coefficients'])); x=float(data['x']); h=float(data.get('step',1e-5)); return (f(x+h)-f(x-h))/(2*h)


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
