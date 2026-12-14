"""Calculate modular exponentiation with validation. Accepts a JSON object on standard input."""

from __future__ import annotations
import csv, hashlib, json, math, random, re, statistics, unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return pow(int(data['base']),int(data['exponent']),int(data['modulus'])) if int(data['modulus'])>0 and int(data['exponent'])>=0 else (_ for _ in ()).throw(ValueError('modulus must be positive and exponent non-negative'))


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
