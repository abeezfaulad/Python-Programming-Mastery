"""Predict a label by majority vote among nearest neighbors. Accepts a JSON object on standard input."""

from __future__ import annotations
import base64, csv, hashlib, hmac, io, ipaddress, json, math, os, pathlib, random, re, shlex, statistics, textwrap, unicodedata, urllib.parse
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    pairs=sorted(zip((math.dist(data['query'],x['features']) for x in data['samples']),[x['label'] for x in data['samples']]))[:max(1,int(data.get('k',3)))]; votes=Counter(label for _,label in pairs); return {'label':votes.most_common(1)[0][0],'neighbors':pairs}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
