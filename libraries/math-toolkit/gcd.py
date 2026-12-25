def run(values: list[int]) -> int:
    """Return the greatest common divisor of a non-empty integer list."""
    from math import gcd

    if not values:
        raise ValueError("values cannot be empty")
    result = 0
    for value in values:
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError("integers required")
        result = gcd(result, value)
    return result
