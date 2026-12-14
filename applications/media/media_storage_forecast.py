"""Project storage requirements from average asset growth. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the media storage forecast workflow."""
    return {'projected_gb':float(data['current_gb'])+float(data['growth_gb_per_month'])*int(data['months']),'additional_gb':float(data['growth_gb_per_month'])*int(data['months'])}


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
