"""Rank notes by the number of query terms found in their text. Accepts a JSON object on standard input."""

from __future__ import annotations
import hashlib, itertools, json, math, random, re, statistics, urllib.parse, ipaddress
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    terms=set(re.findall(r'\w+',data['query'].casefold())); return sorted([{'id':x['id'],'score':len(terms&set(re.findall(r'\w+',x['text'].casefold())))} for x in data['notes']],key=lambda x:x['score'],reverse=True)


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
