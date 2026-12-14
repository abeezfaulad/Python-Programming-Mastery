"""Calculate crop yield per unit area across fields. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return [{'field':x['field'],'yield_per_hectare':float(x['harvest_kg'])/float(x['area_hectares']) if float(x['area_hectares'])>0 else None} for x in data['fields']]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
