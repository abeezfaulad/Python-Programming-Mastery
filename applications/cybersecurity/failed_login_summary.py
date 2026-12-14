"""Summarize failed authentication events by account and source. Accepts a JSON object on standard input."""

from __future__ import annotations
import base64, csv, hashlib, hmac, io, ipaddress, json, math, os, pathlib, random, re, shlex, statistics, textwrap, unicodedata, urllib.parse
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    rows=[x for x in data['events'] if x.get('result')=='failure']; return {'total':len(rows),'by_account':dict(Counter(x['account'] for x in rows)),'by_source':dict(Counter(x['source'] for x in rows))}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
