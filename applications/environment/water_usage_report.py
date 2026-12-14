"""Summarize daily water use and compare with a target. Accepts one JSON object on standard input."""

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
    values=list(map(float,data['litres'])); total=sum(values); target=float(data['daily_target']); return {'total_litres':total,'daily_average':total/len(values) if values else 0,'days_over_target':sum(x>target for x in values)}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
