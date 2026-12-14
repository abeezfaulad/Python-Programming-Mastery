"""Compute gross margin for each product. Accepts one JSON object on standard input."""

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
    return [{'sku':x['sku'],'margin':round(float(x['price'])-float(x['cost']),2),'margin_percent':round(100*(float(x['price'])-float(x['cost']))/float(x['price']),2) if float(x['price']) else None} for x in data['products']]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
