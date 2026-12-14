"""Compare effective prices after discounts and fees. Accepts one JSON object on standard input."""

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
    return sorted([{'name':x['name'],'effective_price':round(float(x['price'])*(1-float(x.get('discount_percent',0))/100)+float(x.get('fee',0)),2)} for x in data['offers']],key=lambda x:x['effective_price'])


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
