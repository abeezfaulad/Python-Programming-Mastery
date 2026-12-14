"""Project compound growth with periodic contributions. Accepts one JSON object on standard input."""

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
    p=float(data['principal']); r=float(data['annual_rate'])/100; n=int(data['years']); c=float(data.get('annual_contribution',0)); return round(p*(1+r)**n + (c*((1+r)**n-1)/r if r else c*n), 2)


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
