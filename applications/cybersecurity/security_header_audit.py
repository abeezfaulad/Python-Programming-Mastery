"""Check a response-header mapping for common browser security headers. Accepts a JSON object on standard input."""

from __future__ import annotations
import base64, csv, hashlib, hmac, io, ipaddress, json, math, os, pathlib, random, re, shlex, statistics, textwrap, unicodedata, urllib.parse
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    headers={k.lower():v for k,v in data['headers'].items()}; required=['content-security-policy','x-content-type-options','strict-transport-security','referrer-policy','frame-ancestors']; return {'present':{k:k in headers for k in required},'missing':[k for k in required if k not in headers]}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
