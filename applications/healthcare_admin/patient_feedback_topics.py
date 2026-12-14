"""Count feedback mentions using a supplied topic keyword map. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the patient feedback topics workflow."""
    return {topic:sum(any(w.casefold() in text.casefold() for w in words) for text in data['feedback']) for topic,words in data['keywords'].items()}


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
