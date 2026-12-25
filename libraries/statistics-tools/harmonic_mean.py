"""harmonic mean utility; Python 3.11+, standard library only."""

from __future__ import annotations


def harmonic_mean(values: list[float]):
    """Perform harmonic mean with explicit validation where needed."""
    if not values or any(value <= 0 for value in values):
        raise ValueError("values must be positive and non-empty")
    return len(values) / sum(1 / value for value in values)


if __name__ == "__main__":
    print(harmonic_mean([2, 3, 6]))
