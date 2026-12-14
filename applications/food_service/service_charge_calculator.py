"""Calculate service charge and tax on a restaurant bill. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, hmac, itertools, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    subtotal=float(data['subtotal']); service=subtotal*float(data.get('service_percent',0))/100; tax=(subtotal+service)*float(data.get('tax_percent',0))/100; return {'service':round(service,2),'tax':round(tax,2),'total':round(subtotal+service+tax,2)}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
