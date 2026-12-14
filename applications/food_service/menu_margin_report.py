"""Calculate menu item contribution margin and percentage. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return [{'item':x['name'],'margin':float(x['price'])-float(x['cost']),'margin_percent':100*(float(x['price'])-float(x['cost']))/float(x['price']) if float(x['price']) else None} for x in data['items']]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
