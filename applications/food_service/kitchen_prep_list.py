"""Aggregate recipe preparation quantities into a consolidated prep list. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    totals=defaultdict(float)
        for recipe in data['recipes']:
            for ingredient,qty in recipe['ingredients'].items(): totals[ingredient]+=float(qty)*int(recipe['portions'])
        return dict(sorted(totals.items()))


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
