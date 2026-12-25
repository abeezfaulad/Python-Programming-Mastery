"""Calculate the digital root of a non-negative integer.

Run this module directly to see a small example.
"""


def digital_root(number):
    if number < 0:
        raise ValueError("number cannot be negative")
    return 0 if number == 0 else 1 + (number - 1) % 9


if __name__ == "__main__":
    print(digital_root(9875))
