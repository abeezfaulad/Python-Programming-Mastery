"""standard error utility; Python 3.11+, standard library only."""

from __future__ import annotations


def standard_error(values: list[float]):
    """Perform standard error with explicit validation where needed."""
    if len(values) < 2:
        raise ValueError("at least two observations are required")
    mean = sum(values) / len(values)
    variance = sum((value - mean) ** 2 for value in values) / (len(values) - 1)
    return (variance / len(values)) ** 0.5


if __name__ == "__main__":
    print(standard_error([2, 4, 6, 8]))
