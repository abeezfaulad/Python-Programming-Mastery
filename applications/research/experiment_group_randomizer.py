"""Assign participants reproducibly to balanced experimental groups. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    items=list(data['participants']); rng=random.Random(data.get('seed',0)); rng.shuffle(items); groups=data['groups']; return {g:items[i::len(groups)] for i,g in enumerate(groups)}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
