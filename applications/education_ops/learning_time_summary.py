"""Summarize learning time by subject and calculate total hours. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    groups=defaultdict(float)
        for x in data['sessions']: groups[x['subject']]+=float(x['minutes'])
        return {'by_subject_hours':{k:v/60 for k,v in groups.items()},'total_hours':sum(groups.values())/60}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
