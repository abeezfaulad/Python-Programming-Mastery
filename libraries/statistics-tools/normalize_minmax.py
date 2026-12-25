"""normalize minmax utility; Python 3.11+, standard library only."""

from __future__ import annotations


def normalize_minmax(values: list[float]):
    """Perform normalize minmax with explicit validation where needed."""
    if not values:
        raise ValueError("values must not be empty")
    low, high = min(values), max(values)
    if low == high:
        return [0.0 for _ in values]
    return [(value - low) / (high - low) for value in values]


if __name__ == "__main__":
    print(normalize_minmax([10, 20, 30]))
