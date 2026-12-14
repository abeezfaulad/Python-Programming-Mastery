"""Pack items into a vehicle by total weight and volume limits. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    items=data['items']; weight=sum(float(x['weight']) for x in items); volume=sum(float(x['volume']) for x in items); return {'weight_used':weight,'volume_used':volume,'within_limits':weight<=float(data['max_weight']) and volume<=float(data['max_volume'])}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
