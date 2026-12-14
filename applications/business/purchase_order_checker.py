"""Validate purchase order quantities and unit prices. Accepts one JSON object on standard input."""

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

def run(data: dict[str, Any]) -> Any:
    """Run the application using a JSON-compatible input mapping."""
    issues=[]
        for i,item in enumerate(data['items'],1):
            if float(item['quantity'])<=0: issues.append(f'line {i}: quantity must be positive')
            if float(item['unit_price'])<0: issues.append(f'line {i}: unit price cannot be negative')
        return {'valid':not issues,'issues':issues}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
