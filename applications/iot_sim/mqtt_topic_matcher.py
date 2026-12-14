"""Match MQTT-style topic filters against concrete topics. Accepts a JSON object on standard input."""

from __future__ import annotations
import hashlib, itertools, json, math, random, re, statistics, urllib.parse, ipaddress
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    match=lambda f,t: len(f.split('/'))==len(t.split('/')) and all(a=='+' or a==b for a,b in zip(f.split('/'),t.split('/'))); return {f:[t for t in data['topics'] if match(f,t)] for f in data['filters']}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
