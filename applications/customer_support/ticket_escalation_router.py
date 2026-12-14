"""Route tickets to escalation when priority or age crosses a threshold. Accepts a JSON object on standard input."""

from __future__ import annotations
import hashlib, itertools, json, math, random, re, statistics, urllib.parse, ipaddress
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return [{'id':x['id'],'escalate':x['priority'] in data.get('critical_priorities',['urgent']) or int(x['age_hours'])>=int(data.get('age_threshold',24))} for x in data['tickets']]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
