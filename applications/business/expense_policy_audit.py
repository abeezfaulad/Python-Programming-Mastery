"""Flag expenses exceeding category limits. Accepts one JSON object on standard input."""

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
    limits=data['limits']; return [{'id':x['id'],'amount':float(x['amount']),'limit':float(limits[x['category']])} for x in data['expenses'] if x['category'] in limits and float(x['amount'])>float(limits[x['category']])]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
