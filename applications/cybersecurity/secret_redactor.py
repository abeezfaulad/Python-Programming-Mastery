"""Redact common token-like values from text before sharing. Accepts a JSON object on standard input."""

from __future__ import annotations
import base64, csv, hashlib, hmac, io, ipaddress, json, math, os, pathlib, random, re, shlex, statistics, textwrap, unicodedata, urllib.parse
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    text=data['text']; patterns=[r'(?i)(api[_-]?key\s*[:=]\s*)[^\s,;]+',r'(?i)(password\s*[:=]\s*)[^\s,;]+',r'(?i)(token\s*[:=]\s*)[^\s,;]+']; return __import__('functools').reduce(lambda s,p:re.sub(p,r'\1[REDACTED]',s),patterns,text)


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
