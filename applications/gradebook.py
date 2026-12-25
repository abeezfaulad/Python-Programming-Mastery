"""Maintain student scores and produce sorted averages.

Run this module directly to see a small example.
"""

from collections import defaultdict


def gradebook(records):
    scores = defaultdict(list)
    for name, score in records:
        if not 0 <= score <= 100:
            raise ValueError("scores must be between 0 and 100")
        scores[name].append(score)
    return [
        {"name": name, "average": sum(values) / len(values)}
        for name, values in sorted(
            scores.items(),
            key=lambda item: (-sum(item[1]) / len(item[1]), item[0].casefold()),
        )
    ]


if __name__ == "__main__":
    print(gradebook([("Asha", 90), ("Ben", 78), ("Asha", 96)]))
