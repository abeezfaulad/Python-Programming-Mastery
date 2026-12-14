"""Project reserve balance over monthly income and expense entries. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    balance=float(data['opening_balance']); rows=[]
        for x in data['months']: balance+=float(x['income'])-float(x['expenses']); rows.append({'month':x['month'],'balance':round(balance,2)})
        return rows


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
