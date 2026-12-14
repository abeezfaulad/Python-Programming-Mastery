"""Flag accounts with privileges outside a supplied role allowlist. Accepts a JSON object on standard input."""

from __future__ import annotations
import hashlib, itertools, json, math, random, re, statistics, urllib.parse, ipaddress
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return [{'account':x['account'],'unexpected':sorted(set(x['privileges'])-set(data['allowed'].get(x['role'],[])))} for x in data['accounts'] if set(x['privileges'])-set(data['allowed'].get(x['role'],[]))]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
