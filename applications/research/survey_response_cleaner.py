"""Normalize survey response whitespace and remove empty responses. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the survey response cleaner workflow."""
    return [{'respondent':x['respondent'],'response':re.sub(r'\s+',' ',x['response']).strip()} for x in data['responses'] if re.sub(r'\s+',' ',x['response']).strip()]


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
