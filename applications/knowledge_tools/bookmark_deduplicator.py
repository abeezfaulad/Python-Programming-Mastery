"""Deduplicate bookmarks by normalized URL while preserving first occurrence. Accepts a JSON object on standard input."""

from __future__ import annotations
import hashlib, itertools, json, math, random, re, statistics, urllib.parse, ipaddress
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    seen=set(); out=[]
        for x in data['bookmarks']:
            key=urllib.parse.urldefrag(x['url'].strip().rstrip('/'))[0].casefold()
            if key not in seen: seen.add(key); out.append(x)
        return out


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
