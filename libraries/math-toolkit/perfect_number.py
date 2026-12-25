def run(number: int) -> bool:
    """Check whether a positive integer equals the sum of its proper divisors."""
    from math import isqrt

    if number < 2:
        return False
    total = 1
    for divisor in range(2, isqrt(number) + 1):
        if number % divisor == 0:
            total += divisor
            if divisor * divisor != number:
                total += number // divisor
    return total == number
