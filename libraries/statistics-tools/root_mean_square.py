"""root mean square utility; Python 3.11+, standard library only."""

from __future__ import annotations


def root_mean_square(values: list[float]):
    """Perform root mean square with explicit validation where needed."""
    if not values:
        raise ValueError("values must not be empty")
    return (sum(value * value for value in values) / len(values)) ** 0.5


if __name__ == "__main__":
    print(root_mean_square([3, 4]))
