"""Build a frequency table with counts and relative proportions.

Run this module directly to see a small example.
"""

from collections import Counter


def frequency_table(values):
    counts = Counter(values)
    total = len(values)
    if total == 0:
        return []
    return [
        {"value": value, "count": count, "fraction": count / total}
        for value, count in counts.most_common()
    ]


if __name__ == "__main__":
    print(frequency_table(["red", "blue", "red", "green", "blue", "red"]))
