"""Compare two environment mappings and report added, removed, and changed keys. Accepts a JSON object on standard input."""

from __future__ import annotations
import base64, csv, hashlib, hmac, io, ipaddress, json, math, os, pathlib, random, re, shlex, statistics, textwrap, unicodedata, urllib.parse
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    a=data['before']; b=data['after']; return {'added':{k:b[k] for k in b.keys()-a.keys()},'removed':sorted(a.keys()-b.keys()),'changed':{k:{'before':a[k],'after':b[k]} for k in a.keys()&b.keys() if a[k]!=b[k]}}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
