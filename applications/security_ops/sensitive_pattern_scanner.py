"""Find likely secret assignments in text without returning the secret value. Accepts a JSON object on standard input."""

from __future__ import annotations
import hashlib, itertools, json, math, random, re, statistics, urllib.parse, ipaddress
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    patterns=[r'(?i)(api[_-]?key|secret|password|token)\s*[:=]\s*([^\s,;]+)']; return [{'line':i,'field':m.group(1)} for i,line in enumerate(data['text'].splitlines(),1) for m in re.finditer(patterns[0],line)]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
