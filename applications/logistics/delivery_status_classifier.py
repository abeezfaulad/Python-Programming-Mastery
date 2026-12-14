"""Classify a delivery from its event history. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    events=set(data['events']); status='delivered' if 'delivered' in events else 'out_for_delivery' if 'out_for_delivery' in events else 'in_transit' if 'picked_up' in events else 'label_created' if 'label_created' in events else 'unknown'; return status


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
