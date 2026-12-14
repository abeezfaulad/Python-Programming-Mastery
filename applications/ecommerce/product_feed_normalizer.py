"""Normalize product records to a consistent field schema. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return [{'id':str(x['id']),'title':str(x['title']).strip(),'price':round(float(x['price']),2),'currency':x.get('currency','INR').upper(),'available':bool(x.get('available',True))} for x in data['products']]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
