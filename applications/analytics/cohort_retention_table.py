"""Calculate cohort retention percentages from cohort activity sets. Accepts a JSON object on standard input."""

from __future__ import annotations
import hashlib, itertools, json, math, random, re, statistics, urllib.parse, ipaddress
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return {cohort:{period:100*len(set(users)&set(data['cohorts'][cohort]))/len(data['cohorts'][cohort]) if data['cohorts'][cohort] else 0 for period,users in periods.items()} for cohort,periods in data['activity'].items()}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
