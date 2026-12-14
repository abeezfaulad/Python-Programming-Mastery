"""Check whether deliveries fall inside promised windows. Accepts one JSON object on standard input."""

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
    return [{'id':x['id'],'on_time':datetime.fromisoformat(x['window_start'])<=datetime.fromisoformat(x['delivered_at'])<=datetime.fromisoformat(x['window_end'])} for x in data['deliveries']]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
