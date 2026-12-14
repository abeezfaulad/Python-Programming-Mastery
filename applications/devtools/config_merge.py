"""Merge nested configuration dictionaries with override precedence. Accepts one JSON object on standard input."""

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
    def merge(a,b):
            out=dict(a)
            for k,v in b.items(): out[k]=merge(out[k],v) if isinstance(out.get(k),dict) and isinstance(v,dict) else v
            return out
        return merge(data.get('base',{}),data.get('override',{}))


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
