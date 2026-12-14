"""Compare two simple table-to-column schema mappings. Accepts a JSON object on standard input."""

from __future__ import annotations
import base64, csv, hashlib, hmac, io, ipaddress, json, math, os, pathlib, random, re, shlex, statistics, textwrap, unicodedata, urllib.parse
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    before=data['before']; after=data['after']; return {t:{'added':sorted(set(after.get(t,[]))-set(before.get(t,[]))),'removed':sorted(set(before.get(t,[]))-set(after.get(t,[])))} for t in sorted(set(before)|set(after)) if set(before.get(t,[]))!=set(after.get(t,[]))}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
