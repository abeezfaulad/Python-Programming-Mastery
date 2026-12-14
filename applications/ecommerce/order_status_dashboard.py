"""Count orders by current status and calculate fulfillment rate. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    counts=Counter(x['status'] for x in data['orders']); total=len(data['orders']); done=counts['shipped']+counts['delivered']; return {'statuses':dict(counts),'fulfilled_percent':100*done/total if total else 100.0}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
