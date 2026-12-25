"""geometric mean utility; Python 3.11+, standard library only."""

from __future__ import annotations


def geometric_mean(values: list[float]):
    """Perform geometric mean with explicit validation where needed."""
    if not values or any(value <= 0 for value in values):
        raise ValueError("values must be positive and non-empty")
    product = 1.0
    for value in values:
        product *= value
    return product ** (1 / len(values))


if __name__ == "__main__":
    print(geometric_mean([1, 4, 16]))
