"""Report invalid JSON Lines with line numbers. Accepts one JSON object on standard input."""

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
    errors=[]
        for n,line in enumerate(data['text'].splitlines(),1):
            if line.strip():
                try: json.loads(line)
                except json.JSONDecodeError as exc: errors.append({'line':n,'error':exc.msg})
        return {'valid':not errors,'errors':errors}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
