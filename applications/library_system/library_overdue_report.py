"""Find loans returned after their due dates. Accepts a JSON object on standard input."""

from __future__ import annotations
import hashlib, itertools, json, math, random, re, statistics, urllib.parse, ipaddress
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return [{'member':x['member'],'book':x['book'],'days_late':(date.fromisoformat(x['returned'])-date.fromisoformat(x['due'])).days} for x in data['loans'] if date.fromisoformat(x['returned'])>date.fromisoformat(x['due'])]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
