"""weighted median utility; Python 3.11+, standard library only."""

from __future__ import annotations


def weighted_median(values: list[float], weights: list[float]):
    """Perform weighted median with explicit validation where needed."""
    if len(values) != len(weights) or not values:
        raise ValueError("values and weights must be non-empty and equally sized")
    if any(w < 0 for w in weights) or sum(weights) <= 0:
        raise ValueError("weights must be non-negative with a positive total")
    pairs = sorted(zip(values, weights))
    half, running = sum(weights) / 2, 0.0
    for value, weight in pairs:
        running += weight
        if running >= half:
            return value
    return pairs[-1][0]


if __name__ == "__main__":
    print(weighted_median([1, 4, 9], [1, 3, 1]))
