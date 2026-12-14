"""Calculate attainment percentage and gap for named KPIs. Accepts a JSON object on standard input."""

from __future__ import annotations
import hashlib, itertools, json, math, random, re, statistics, urllib.parse, ipaddress
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return {k:{'actual':float(v),'target':float(data['targets'][k]),'attainment_percent':100*float(v)/float(data['targets'][k]) if float(data['targets'][k]) else None,'gap':float(data['targets'][k])-float(v)} for k,v in data['actual'].items() if k in data['targets']}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
