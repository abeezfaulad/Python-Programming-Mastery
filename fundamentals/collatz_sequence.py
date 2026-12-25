"""Generate the Collatz sequence until it reaches one.

Run this module directly to see a small example.
"""


def sequence(start):
    if start <= 0:
        raise ValueError("start must be positive")
    values = [start]
    while values[-1] != 1:
        current = values[-1]
        values.append(current // 2 if current % 2 == 0 else 3 * current + 1)
    return values


if __name__ == "__main__":
    print(sequence(19))
