"""Calculate break-even sales volume. Accepts one JSON object on standard input."""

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
    fixed=float(data['fixed_cost']); price=float(data['price']); variable=float(data['variable_cost']); margin=price-variable; return {'units': None if margin<=0 else math.ceil(fixed/margin), 'contribution_margin':round(margin,2)}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
