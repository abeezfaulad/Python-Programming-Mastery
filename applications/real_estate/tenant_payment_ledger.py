"""Summarize paid, due, and overdue tenant balances. Accepts a JSON object on standard input."""

from __future__ import annotations
import hashlib, itertools, json, math, random, re, statistics, urllib.parse, ipaddress
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    today=date.fromisoformat(data.get('today',date.today().isoformat())); return [{'tenant':x['tenant'],'balance':float(x['rent'])-float(x['paid']),'overdue':date.fromisoformat(x['due'])<today and float(x['paid'])<float(x['rent'])} for x in data['payments']]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
