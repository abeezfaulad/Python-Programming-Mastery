"""trimmed mean utility; Python 3.11+, standard library only."""

from __future__ import annotations


def trimmed_mean(values: list[float], proportion: float = 0.1):
    """Perform trimmed mean with explicit validation where needed."""
    if not values:
        raise ValueError("values must not be empty")
    if not 0 <= proportion < 0.5:
        raise ValueError("proportion must be in [0, 0.5)")
    ordered = sorted(values)
    cut = int(len(ordered) * proportion)
    kept = ordered[cut : len(ordered) - cut] if cut else ordered
    return sum(kept) / len(kept)


if __name__ == "__main__":
    print(trimmed_mean([1, 2, 3, 100], 0.25))
