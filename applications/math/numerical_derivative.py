"""Estimate a polynomial derivative with a central finite difference."""

import json
import math
import sys


def run(data: dict) -> float:
    """Approximate the derivative of a polynomial at the requested point."""
    coefficients = [float(value) for value in data["coefficients"]]
    point = float(data["x"])
    step = float(data.get("step", 1e-5))

    if not coefficients or not all(math.isfinite(value) for value in coefficients):
        raise ValueError("coefficients must be finite numbers")
    if not math.isfinite(point):
        raise ValueError("x must be finite")
    if not math.isfinite(step) or step <= 0:
        raise ValueError("step must be a positive finite number")

    def polynomial(x: float) -> float:
        result = 0.0
        for coefficient in coefficients:
            result = result * x + coefficient
        return result

    return (polynomial(point + step) - polynomial(point - step)) / (2 * step)


def main() -> None:
    print(json.dumps(run(json.load(sys.stdin))))


if __name__ == "__main__":
    main()
