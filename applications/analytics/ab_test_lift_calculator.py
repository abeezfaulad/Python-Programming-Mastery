"""Calculate relative lift between control and treatment conversion rates. Accepts a JSON object on standard input."""

from __future__ import annotations
import hashlib, itertools, json, math, random, re, statistics, urllib.parse, ipaddress
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    a=float(data['control_conversions'])/int(data['control_visitors']); b=float(data['variant_conversions'])/int(data['variant_visitors']); return {'control_rate':a,'variant_rate':b,'absolute_lift':b-a,'relative_lift_percent':100*(b-a)/a if a else None}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
