"""Create alternating focus and break blocks. Accepts one JSON object on standard input."""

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
    focus=int(data.get('focus',25)); short=int(data.get('short_break',5)); long=int(data.get('long_break',15)); rounds=int(data['rounds']); return [{'type':'focus' if i%2==0 else ('long_break' if i==2*rounds-1 else 'short_break'),'minutes':focus if i%2==0 else (long if i==2*rounds-1 else short)} for i in range(2*rounds-1)]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
