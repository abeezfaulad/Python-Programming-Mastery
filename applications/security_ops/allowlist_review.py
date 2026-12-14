"""Find duplicate or malformed entries in an IP allowlist. Accepts a JSON object on standard input."""

from __future__ import annotations
import hashlib, itertools, json, math, random, re, statistics, urllib.parse, ipaddress
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    items=data['entries']; valid=[]; invalid=[]
        for x in items:
            try: valid.append(str(ipaddress.ip_network(x,strict=False)))
            except ValueError: invalid.append(x)
        return {'invalid':invalid,'duplicates':[k for k,n in Counter(valid).items() if n>1]}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
