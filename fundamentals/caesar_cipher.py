"""Encrypt and decrypt ASCII alphabetic text with a Caesar shift.

Run this module directly to see a small example.
"""


def transform(text, shift):
    result = []
    for char in text:
        if char.isascii() and char.isalpha():
            base = ord("A") if char.isupper() else ord("a")
            result.append(chr((ord(char) - base + shift) % 26 + base))
        else:
            result.append(char)
    return "".join(result)


if __name__ == "__main__":
    print(transform("Meet at 5!", 3))
