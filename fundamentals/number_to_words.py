"""Convert integers from zero through 999 into English words.

Run this module directly to see a small example.
"""

ONES = [
    "zero",
    "one",
    "two",
    "three",
    "four",
    "five",
    "six",
    "seven",
    "eight",
    "nine",
    "ten",
    "eleven",
    "twelve",
    "thirteen",
    "fourteen",
    "fifteen",
    "sixteen",
    "seventeen",
    "eighteen",
    "nineteen",
]
TENS = [
    "",
    "",
    "twenty",
    "thirty",
    "forty",
    "fifty",
    "sixty",
    "seventy",
    "eighty",
    "ninety",
]


def words(number):
    if not 0 <= number <= 999:
        raise ValueError("number must be between 0 and 999")
    if number < 20:
        return ONES[number]
    if number < 100:
        return TENS[number // 10] + ("-" + ONES[number % 10] if number % 10 else "")
    remainder = number % 100
    suffix = " " + words(remainder) if remainder else ""
    return ONES[number // 100] + " hundred" + suffix


if __name__ == "__main__":
    print(words(342))
