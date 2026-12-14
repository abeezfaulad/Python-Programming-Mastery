"""Check that a sequence of approvals contains all required roles. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    required=data['required_roles']; approved={x['role'] for x in data['approvals'] if x.get('approved')}; return {'complete':set(required)<=approved,'missing':sorted(set(required)-approved)}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
