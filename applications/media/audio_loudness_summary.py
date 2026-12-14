"""Summarize supplied audio loudness measurements. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the audio loudness summary workflow."""
    v=list(map(float,data['lufs'])); return {'mean_lufs':statistics.mean(v) if v else None,'peak_lufs':max(v) if v else None,'range_lu':max(v)-min(v) if v else 0}


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
