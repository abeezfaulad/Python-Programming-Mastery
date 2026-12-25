"""Check primality using trial division up to the square root."""

from math import isqrt


def is_prime(number: int) -> bool:
    return number >= 2 and all(
        number % divisor for divisor in range(2, isqrt(number) + 1)
    )


if __name__ == "__main__":
    try:
        print("Prime" if is_prime(int(input("Integer: "))) else "Not prime")
    except ValueError:
        print("Enter a valid integer.")
