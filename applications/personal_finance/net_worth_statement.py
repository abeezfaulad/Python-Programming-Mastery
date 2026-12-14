"""Calculate net worth from listed assets and liabilities. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    assets=sum(map(float,data['assets'].values())); liabilities=sum(map(float,data['liabilities'].values())); return {'assets':assets,'liabilities':liabilities,'net_worth':assets-liabilities}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
