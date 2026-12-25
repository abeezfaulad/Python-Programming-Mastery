"""Find a polynomial root in a sign-changing interval by bisection."""

import json
import math
import sys


def run(data: dict) -> float:
    """Approximate a polynomial root using the bisection method."""
    coefficients = [float(value) for value in data["coefficients"]]
    lower, upper = map(float, data["interval"])
    iterations = int(data.get("iterations", 80))

    if not coefficients or not all(math.isfinite(value) for value in coefficients):
        raise ValueError("coefficients must be finite numbers")
    if not math.isfinite(lower) or not math.isfinite(upper) or lower >= upper:
        raise ValueError("interval bounds must be finite and increasing")
    if iterations <= 0:
        raise ValueError("iterations must be positive")

    def polynomial(x: float) -> float:
        result = 0.0
        for coefficient in coefficients:
            result = result * x + coefficient
        return result

    lower_value = polynomial(lower)
    upper_value = polynomial(upper)
    if lower_value == 0:
        return lower
    if upper_value == 0:
        return upper
    if lower_value * upper_value > 0:
        raise ValueError("interval must bracket a sign change")

    for _ in range(iterations):
        midpoint = (lower + upper) / 2
        midpoint_value = polynomial(midpoint)
        if midpoint_value == 0:
            return midpoint
        if lower_value * midpoint_value <= 0:
            upper = midpoint
            upper_value = midpoint_value
        else:
            lower = midpoint
            lower_value = midpoint_value

    return (lower + upper) / 2


def main() -> None:
    print(json.dumps(run(json.load(sys.stdin))))


if __name__ == "__main__":
    main()
