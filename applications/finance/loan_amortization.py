"""Calculate a fixed-payment loan amortization schedule. Accepts one JSON object on standard input."""

from __future__ import annotations

import csv
import hashlib
import io
import json
import math
import random
import re
import statistics
import textwrap
import unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any

def loan_schedule(principal: float, annual_rate: float, months: int) -> list[dict[str, float]]:
    if principal <= 0 or months <= 0 or annual_rate < 0: raise ValueError('principal/months must be positive and rate non-negative')
    rate = annual_rate / 1200
    payment = principal / months if rate == 0 else principal * rate / (1 - (1 + rate) ** -months)
    balance, rows = principal, []
    for month in range(1, months + 1):
        interest = balance * rate
        paid = min(balance + interest, payment)
        balance = max(0.0, balance + interest - paid)
        rows.append({'month': month, 'payment': round(paid, 2), 'interest': round(interest, 2), 'principal': round(paid-interest, 2), 'balance': round(balance, 2)})
    return rows

def run(data: dict[str, Any]) -> Any:
    """Run the application using a JSON-compatible input mapping."""
    return loan_schedule(float(data['principal']), float(data['annual_rate']), int(data['months']))


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
