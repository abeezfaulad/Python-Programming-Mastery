"""Detect a four-in-a-row in a supplied rectangular board. Accepts one JSON object on standard input."""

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
    b=data['board']; rows=len(b); cols=len(b[0]) if rows else 0; winner=None
        for r in range(rows):
            for c in range(cols):
                token=b[r][c]
                if token in (None,''): continue
                for dr,dc in ((0,1),(1,0),(1,1),(1,-1)):
                    cells=[(r+i*dr,c+i*dc) for i in range(4)]
                    if all(0<=rr<rows and 0<=cc<cols and b[rr][cc]==token for rr,cc in cells): winner=token
        return winner


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
