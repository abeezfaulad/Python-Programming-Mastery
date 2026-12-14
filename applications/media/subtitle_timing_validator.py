"""Find subtitle cues with invalid or overlapping timestamps. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the subtitle timing validator workflow."""
    cues=sorted(data['cues'],key=lambda x:x['start_ms']); return [{'index':i,'invalid':int(x['end_ms'])<=int(x['start_ms']),'overlap_previous':i>0 and int(x['start_ms'])<int(cues[i-1]['end_ms'])} for i,x in enumerate(cues)]


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
