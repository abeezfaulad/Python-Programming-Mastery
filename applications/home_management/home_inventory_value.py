"""Calculate total replacement value of household inventory. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    rows=data['items']; return {'total_value':round(sum(float(x['quantity'])*float(x['unit_value']) for x in rows),2),'item_count':sum(int(x['quantity']) for x in rows)}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
