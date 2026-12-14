"""Flag files whose suffix is outside a supplied allowlist. Accepts a JSON object on standard input."""

from __future__ import annotations
import base64, csv, hashlib, hmac, io, ipaddress, json, math, os, pathlib, random, re, shlex, statistics, textwrap, unicodedata, urllib.parse
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    allowed={x.lower() if x.startswith('.') else '.'+x.lower() for x in data['allowed']}; return [{'file':p,'extension':pathlib.Path(p).suffix.lower(),'allowed':pathlib.Path(p).suffix.lower() in allowed} for p in data['files']]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
