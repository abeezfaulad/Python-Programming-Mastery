"""Calculate progressive tax from supplied bracket definitions. Accepts one JSON object on standard input."""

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
    income=float(data['income']); tax=0.0; lower=0.0
        for upper,rate in data['brackets']:
            taxable=max(0,min(income,float(upper))-lower); tax+=taxable*float(rate)/100; lower=float(upper)
            if income<=lower: break
        return round(tax,2)


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
