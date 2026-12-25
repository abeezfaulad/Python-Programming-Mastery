"""Decode Roman numerals using subtractive notation.

Run this module directly to see a small example.
"""


def decode(text):
    values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    if not text or any(char not in values for char in text):
        raise ValueError("invalid Roman numeral symbols")
    total = 0
    for index, char in enumerate(text):
        value = values[char]
        if index + 1 < len(text) and value < values[text[index + 1]]:
            total -= value
        else:
            total += value
    return total


if __name__ == "__main__":
    print(decode("MCMXCIV"))
