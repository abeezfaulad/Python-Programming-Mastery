"""Split travel expenses across participants with equal shares. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    total=sum(float(x['amount']) for x in data['expenses']); people=data['participants']; share=total/len(people) if people else 0; return {'total':round(total,2),'per_person':round(share,2),'shares':{p:round(share,2) for p in people}}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
