"""Assign tickets to categories using a user-provided keyword map. Accepts a JSON object on standard input."""

from __future__ import annotations
import hashlib, itertools, json, math, random, re, statistics, urllib.parse, ipaddress
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return [{'id':x['id'],'category':next((k for k,words in data['keywords'].items() if any(w.casefold() in x['text'].casefold() for w in words)),'other')} for x in data['tickets']]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
