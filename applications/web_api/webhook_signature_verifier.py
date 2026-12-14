"""Verify an HMAC-SHA256 webhook signature for a supplied payload and secret. Accepts a JSON object on standard input."""

from __future__ import annotations
import base64, csv, hashlib, hmac, io, ipaddress, json, math, os, pathlib, random, re, shlex, statistics, textwrap, unicodedata, urllib.parse
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    actual=hmac.new(data['secret'].encode(),data['payload'].encode(),hashlib.sha256).hexdigest(); supplied=data['signature'].removeprefix('sha256='); return hmac.compare_digest(actual,supplied.lower())


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
