"""Create a reproducibly scrambled word. Accepts one JSON object on standard input."""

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
    word=data['word']; chars=list(word); random.Random(data.get('seed',0)).shuffle(chars); scrambled=''.join(chars)
        if scrambled==word and len(chars)>1: chars=chars[1:]+chars[:1]; scrambled=''.join(chars)
        return {'scrambled':scrambled,'length':len(word)}


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
