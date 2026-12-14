"""Find menu items missing required allergen declarations. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    required=set(data['required_allergens']); return [{'item':x['name'],'missing':sorted(required-set(x.get('allergens',[])))} for x in data['items'] if required-set(x.get('allergens',[]))]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
