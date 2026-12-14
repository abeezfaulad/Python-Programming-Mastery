"""Classify administrative document deadlines by due date. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    today=date.fromisoformat(data.get('today',date.today().isoformat())); return [{'document':x['name'],'days_left':(date.fromisoformat(x['due'])-today).days,'status':'overdue' if date.fromisoformat(x['due'])<today else 'upcoming'} for x in data['documents']]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
