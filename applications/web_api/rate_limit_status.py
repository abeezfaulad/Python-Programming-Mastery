"""Calculate remaining requests and reset wait from rate-limit metadata. Accepts a JSON object on standard input."""

from __future__ import annotations
import base64, csv, hashlib, hmac, io, ipaddress, json, math, os, pathlib, random, re, shlex, statistics, textwrap, unicodedata, urllib.parse
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    limit=int(data['limit']); used=int(data['used']); return {'remaining':max(0,limit-used),'exceeded':used>=limit,'reset_in_seconds':max(0,int(data.get('reset_epoch',0))-int(data.get('now_epoch',0)))}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
