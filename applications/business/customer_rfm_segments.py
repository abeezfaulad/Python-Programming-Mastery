"""Assign simple recency-frequency-monetary labels. Accepts one JSON object on standard input."""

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
    out=[]
        for c in data['customers']:
            r=int(c['days_since_purchase']); f=int(c['orders']); m=float(c['spend']); segment='champion' if r<=30 and f>=5 and m>=500 else ('at_risk' if r>90 and f>=3 else ('new' if f==1 else 'regular')); out.append({'customer':c['id'],'segment':segment})
        return out


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
