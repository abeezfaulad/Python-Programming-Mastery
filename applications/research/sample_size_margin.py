"""Estimate sample size for a proportion at a confidence z-score and margin. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    p=float(data.get('proportion',0.5)); z=float(data.get('z_score',1.96)); e=float(data['margin']); return math.ceil(z*z*p*(1-p)/(e*e)) if 0<e<1 else (_ for _ in ()).throw(ValueError('margin must be between zero and one'))


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
