"""Hide credentials in a database connection URL. Accepts a JSON object on standard input."""

from __future__ import annotations
import base64, csv, hashlib, hmac, io, ipaddress, json, math, os, pathlib, random, re, shlex, statistics, textwrap, unicodedata, urllib.parse
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    p=urllib.parse.urlsplit(data['url']); host=p.hostname or ''; host+=f':{p.port}' if p.port else ''; return urllib.parse.urlunsplit((p.scheme,'[REDACTED]@'+host if p.username or p.password else host,p.path,p.query,p.fragment))


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
