"""Summarize minimum, maximum, and latest observed prices. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    v=[float(x['price']) for x in data['history']]; return {'minimum':min(v) if v else None,'maximum':max(v) if v else None,'latest':v[-1] if v else None,'change':v[-1]-v[0] if len(v)>1 else 0}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
