"""Convert integers from 1 through 3999 to Roman numerals.

Run this module directly to see a small example.
"""


def encode(number):
    if not 1 <= number <= 3999:
        raise ValueError("number must be between 1 and 3999")
    pairs = [
        (1000, "M"),
        (900, "CM"),
        (500, "D"),
        (400, "CD"),
        (100, "C"),
        (90, "XC"),
        (50, "L"),
        (40, "XL"),
        (10, "X"),
        (9, "IX"),
        (5, "V"),
        (4, "IV"),
        (1, "I"),
    ]
    result = []
    for value, symbol in pairs:
        count, number = divmod(number, value)
        result.append(symbol * count)
    return "".join(result)


if __name__ == "__main__":
    print(encode(1994))
