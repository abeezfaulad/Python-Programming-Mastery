"""Estimate paint volume from wall area and stated coverage. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    area=float(data['wall_area']); coats=max(1,int(data.get('coats',2))); coverage=float(data['coverage_per_litre']); return {'litres':math.ceil(area*coats/coverage*10)/10,'coats':coats}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
