"""Summarize a CSV containing date,category,amount columns."""

import csv
from collections import defaultdict
from pathlib import Path


def summarize_csv(path: str) -> dict[str, float]:
    totals: defaultdict[str, float] = defaultdict(float)
    with Path(path).open(newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            category, amount = row["category"].strip(), float(row["amount"])
            if amount < 0:
                raise ValueError("Expense amounts cannot be negative.")
            totals[category] += amount
    return dict(totals)
