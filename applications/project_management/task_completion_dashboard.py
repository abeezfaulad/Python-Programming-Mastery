"""Summarize task counts by status and completion percentage. Accepts a JSON object on standard input."""

from __future__ import annotations
import hashlib, itertools, json, math, random, re, statistics, urllib.parse, ipaddress
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    counts=Counter(x['status'] for x in data['tasks']); total=len(data['tasks']); done=counts['done']; return {'counts':dict(counts),'completion_percent':100*done/total if total else 100}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
