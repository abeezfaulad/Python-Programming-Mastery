"""linear interpolate utility; Python 3.11+, standard library only."""

from __future__ import annotations


def linear_interpolate(x: float, x0: float, y0: float, x1: float, y1: float):
    """Perform linear interpolate with explicit validation where needed."""
    if x0 == x1:
        raise ValueError("x0 and x1 must differ")
    return y0 + (x - x0) * (y1 - y0) / (x1 - x0)


if __name__ == "__main__":
    print(linear_interpolate(5, 0, 10, 10, 30))
