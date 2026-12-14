"""Summarize Unix permission bits for supplied octal modes. Accepts a JSON object on standard input."""

from __future__ import annotations
import base64, csv, hashlib, hmac, io, ipaddress, json, math, os, pathlib, random, re, shlex, statistics, textwrap, unicodedata, urllib.parse
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return [{'mode':m,'world_writable':bool(int(str(m),8)&0o002),'group_writable':bool(int(str(m),8)&0o020),'owner_executable':bool(int(str(m),8)&0o100)} for m in data['modes']]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
