"""Calculate cart subtotal, discount, tax, and shipping. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    subtotal=sum(float(x['price'])*int(x['quantity']) for x in data['items']); discount=subtotal*float(data.get('discount_percent',0))/100; taxable=max(0,subtotal-discount); tax=taxable*float(data.get('tax_percent',0))/100; shipping=float(data.get('shipping',0)); return {'subtotal':subtotal,'discount':discount,'tax':tax,'shipping':shipping,'total':round(taxable+tax+shipping,2)}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
