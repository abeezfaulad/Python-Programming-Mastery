"""Generate a Markdown table of contents from headings. Accepts one JSON object on standard input."""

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
    return '\n'.join('  '*max(0,len(m.group(1))-1)+f"- [{m.group(2).strip()}](#{re.sub(r'[^a-z0-9 -]','',m.group(2).lower()).strip().replace(' ','-')})" for m in re.finditer(r'^(#{1,6})\s+(.+)$',data['markdown'],re.M))


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
