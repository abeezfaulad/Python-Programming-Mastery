"""z scores utility; Python 3.11+, standard library only."""

from __future__ import annotations


def z_scores(values: list[float]):
    """Perform z scores with explicit validation where needed."""
    if len(values) < 2:
        raise ValueError("at least two observations are required")
    mean = sum(values) / len(values)
    variance = sum((value - mean) ** 2 for value in values) / len(values)
    if variance == 0:
        return [0.0 for _ in values]
    deviation = variance**0.5
    return [(value - mean) / deviation for value in values]


if __name__ == "__main__":
    print(z_scores([2, 4, 6, 8]))
