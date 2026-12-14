"""Parse URL components without making a network request. Accepts a JSON object on standard input."""

from __future__ import annotations
import base64, csv, hashlib, hmac, io, ipaddress, json, math, os, pathlib, random, re, shlex, statistics, textwrap, unicodedata, urllib.parse
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    p=urllib.parse.urlsplit(data['url']); return {'scheme':p.scheme,'host':p.hostname,'port':p.port,'path':p.path,'query':urllib.parse.parse_qs(p.query),'fragment':p.fragment}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
