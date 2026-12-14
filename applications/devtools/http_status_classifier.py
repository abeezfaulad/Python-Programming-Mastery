"""Classify HTTP status codes into broad response groups. Accepts one JSON object on standard input."""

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
    return [{'code':int(c),'class': 'informational' if 100<=int(c)<200 else 'success' if 200<=int(c)<300 else 'redirect' if 300<=int(c)<400 else 'client_error' if 400<=int(c)<500 else 'server_error' if 500<=int(c)<600 else 'invalid'} for c in data['codes']]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
