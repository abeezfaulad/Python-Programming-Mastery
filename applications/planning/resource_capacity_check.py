"""Detect resource demand that exceeds available capacity. Accepts one JSON object on standard input."""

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
    return {k:{'demand':sum(float(x.get(k,0)) for x in data['demands']),'capacity':float(v),'over_capacity':sum(float(x.get(k,0)) for x in data['demands'])>float(v)} for k,v in data['capacity'].items()}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
