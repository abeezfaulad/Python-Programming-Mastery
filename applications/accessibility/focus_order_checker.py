"""Detect duplicate or negative tabindex values in a control sequence. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    values=[int(x.get('tabindex',0)) for x in data['controls']]; return {'negative':[i for i,v in enumerate(values) if v<0],'duplicates':[v for v,n in Counter(values).items() if n>1 and v>0]}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
