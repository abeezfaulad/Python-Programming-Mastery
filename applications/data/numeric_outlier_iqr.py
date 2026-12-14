"""Flag numeric outliers using the 1.5 IQR rule. Accepts one JSON object on standard input."""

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
    values=sorted(float(x) for x in data['values']);
        if len(values)<4: return []
        mid=len(values)//2; lower=values[:mid]; upper=values[(len(values)+1)//2:]; q1=statistics.median(lower); q3=statistics.median(upper); spread=q3-q1; return [x for x in values if x<q1-1.5*spread or x>q3+1.5*spread]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
