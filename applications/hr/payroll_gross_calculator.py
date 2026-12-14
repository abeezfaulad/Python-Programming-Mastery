"""Calculate gross pay from regular and overtime hours. Accepts a JSON object on standard input."""

from __future__ import annotations
import hashlib, itertools, json, math, random, re, statistics, urllib.parse, ipaddress
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    regular=min(float(data['hours']),float(data['standard_hours']))*float(data['hourly_rate']); overtime=max(0,float(data['hours'])-float(data['standard_hours']))*float(data['hourly_rate'])*float(data.get('overtime_multiplier',1.5)); return {'regular':regular,'overtime':overtime,'gross':regular+overtime}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
