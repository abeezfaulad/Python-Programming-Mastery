"""Build a shuffled vocabulary practice set with deterministic seed. Accepts one JSON object on standard input."""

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
    items=list(data['words'].items()); random.Random(data.get('seed',0)).shuffle(items); return [{'term':k,'meaning':v} for k,v in items[:int(data.get('limit',len(items)))]]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
