"""Find child records whose foreign key is absent from the parent key set. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the foreign key integrity check workflow."""
    parents=set(data['parent_keys']); return [i for i,x in enumerate(data['children']) if x.get(data['foreign_key']) not in parents]


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
