"""Update a hangman game state with a guessed letter. Accepts one JSON object on standard input."""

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
    word=data['word'].lower(); guessed=set(x.lower() for x in data.get('guessed',[])); guessed.add(data['letter'].lower()); return {'display':' '.join(c if c in guessed or not c.isalpha() else '_' for c in word),'won':all(not c.isalpha() or c in guessed for c in word),'guessed':sorted(guessed)}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
