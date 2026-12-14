"""Flag stock items at or below their reorder points. Accepts one JSON object on standard input."""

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
    return [{'sku':x['sku'],'reorder_quantity':max(0,int(x['target_stock'])-int(x['on_hand']))} for x in data['items'] if int(x['on_hand'])<=int(x['reorder_point'])]


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
