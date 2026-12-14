"""Classify milestones as completed, overdue, or upcoming. Accepts a JSON object on standard input."""

from __future__ import annotations
import hashlib, itertools, json, math, random, re, statistics, urllib.parse, ipaddress
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    today=date.fromisoformat(data.get('today',date.today().isoformat())); return [{'name':x['name'],'status':'complete' if x.get('complete') else 'overdue' if date.fromisoformat(x['due'])<today else 'upcoming'} for x in data['milestones']]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
