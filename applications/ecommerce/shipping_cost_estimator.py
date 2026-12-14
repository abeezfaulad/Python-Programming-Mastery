"""Estimate shipping using a supplied zone and weight rate table. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    zone=data['zone']; weight=float(data['weight_kg']); rule=data['rates'][zone]; return round(float(rule['base'])+weight*float(rule['per_kg']),2)


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
