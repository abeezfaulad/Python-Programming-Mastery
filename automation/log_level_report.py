"""Summarize common severity labels in plain-text application logs."""

import re
from collections import Counter
from collections.abc import Iterable

LEVELS = ("DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL")


def summarize_levels(lines: Iterable[str]) -> dict[str, int]:
    """Count whole-word log-level labels, case-insensitively."""
    counts = Counter({level: 0 for level in LEVELS})
    pattern = re.compile(r"\b(" + "|".join(LEVELS) + r")\b", re.IGNORECASE)
    for line in lines:
        for match in pattern.finditer(line):
            counts[match.group(1).upper()] += 1
    return dict(counts)


if __name__ == "__main__":
    print(summarize_levels(["INFO started", "ERROR failed", "warning: retry"]))
