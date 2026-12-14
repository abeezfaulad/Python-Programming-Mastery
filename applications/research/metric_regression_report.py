"""Compare metric values between baseline and candidate experiment runs. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the metric regression report workflow."""
    return {k:{'baseline':float(data['baseline'][k]),'candidate':float(data['candidate'][k]),'delta':float(data['candidate'][k])-float(data['baseline'][k])} for k in data['baseline'].keys()&data['candidate'].keys()}


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
