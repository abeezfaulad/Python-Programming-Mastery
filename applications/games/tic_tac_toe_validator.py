"""Validate a 3x3 tic-tac-toe board and detect a winner. Accepts one JSON object on standard input."""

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
    b=data['board']; lines=[b[i] for i in range(3)]+[[b[r][c] for r in range(3)] for c in range(3)]+[[b[i][i] for i in range(3)],[b[i][2-i] for i in range(3)]]; winners=[line[0] for line in lines if line[0] in ('X','O') and len(set(line))==1]; return {'valid':len(b)==3 and all(len(r)==3 for r in b),'winner':winners[0] if winners else None,'draw':not winners and all(c in ('X','O') for row in b for c in row)}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
