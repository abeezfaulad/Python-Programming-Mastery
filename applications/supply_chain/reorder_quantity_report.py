"""Calculate replenishment quantities to reach target stock levels. Accepts a JSON object on standard input."""

from __future__ import annotations
import hashlib, itertools, json, math, random, re, statistics, urllib.parse, ipaddress
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return {x['sku']:max(0,int(x['target'])-int(x['on_hand'])) for x in data['items'] if int(x['on_hand'])<=int(x['reorder_point'])}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
