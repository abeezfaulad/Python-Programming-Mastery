"""Flag support tickets that exceed their response or resolution targets. Accepts a JSON object on standard input."""

from __future__ import annotations
import hashlib, itertools, json, math, random, re, statistics, urllib.parse, ipaddress
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return [{'ticket':x['id'],'response_breached':float(x['response_minutes'])>float(data['response_sla']),'resolution_breached':float(x['resolution_hours'])>float(data['resolution_sla'])} for x in data['tickets']]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
