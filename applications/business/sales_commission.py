"""Calculate tiered commission from supplied sales thresholds. Accepts one JSON object on standard input."""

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
    sales=float(data['sales']); tiers=sorted(data['tiers'],key=lambda x:float(x['threshold'])); rate=0.0
        for tier in tiers:
            if sales>=float(tier['threshold']): rate=float(tier['rate'])
        return round(sales*rate/100,2)


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
