"""Find the highest rolling average demand window in a time series. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the peak demand window workflow."""
    v=list(map(float,data['readings'])); w=max(1,int(data.get('window',3))); windows=[(sum(v[i:i+w])/w,i) for i in range(max(0,len(v)-w+1))]; best=max(windows,default=(None,None)); return {'average':best[0],'start_index':best[1]}


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
