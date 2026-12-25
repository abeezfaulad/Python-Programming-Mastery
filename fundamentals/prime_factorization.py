"""Return the prime factors of an integer with multiplicity.

Run this module directly to see a small example.
"""


def factorize(number):
    if number < 2:
        raise ValueError("number must be at least 2")
    factors = []
    divisor = 2
    while divisor * divisor <= number:
        while number % divisor == 0:
            factors.append(divisor)
            number //= divisor
        divisor = 3 if divisor == 2 else divisor + 2
    if number > 1:
        factors.append(number)
    return factors


if __name__ == "__main__":
    print(factorize(360))
