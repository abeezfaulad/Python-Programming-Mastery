"""Calculate invoice line totals, tax, and grand total. Accepts one JSON object on standard input."""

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
    lines=[{'description':x['description'],'amount':round(float(x['quantity'])*float(x['unit_price']),2)} for x in data['items']]; sub=sum(x['amount'] for x in lines); tax=sub*float(data.get('tax_rate',0))/100; return {'lines':lines,'subtotal':round(sub,2),'tax':round(tax,2),'total':round(sub+tax,2)}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
