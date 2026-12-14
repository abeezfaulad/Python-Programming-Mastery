"""Solve a 2x2 linear system using Cramer's rule. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    a,b,c,d,e,f=map(float,data['coefficients']); det=a*d-b*c; return {'x':(e*d-b*f)/det,'y':(a*f-e*c)/det} if det else None


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
