"""Summarize passed, failed, and skipped test cases. Accepts a JSON object on standard input."""

from __future__ import annotations
import base64, csv, hashlib, hmac, io, ipaddress, json, math, os, pathlib, random, re, shlex, statistics, textwrap, unicodedata, urllib.parse
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    rows=data['tests']; counts=Counter(x['status'].lower() for x in rows); return {'passed':counts['passed'],'failed':counts['failed'],'skipped':counts['skipped'],'total':len(rows),'success_rate':counts['passed']/len(rows) if rows else 1.0}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
