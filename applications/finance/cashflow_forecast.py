"""Forecast a running cash balance from monthly entries. Accepts one JSON object on standard input."""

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
    balance=float(data.get('opening_balance',0)); rows=[]
        for item in data['months']:
            net=float(item.get('income',0))-float(item.get('expenses',0)); balance+=net; rows.append({'period':item['period'],'net':round(net,2),'closing_balance':round(balance,2)})
        return rows


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
