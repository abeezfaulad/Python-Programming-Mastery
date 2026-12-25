"""Check a phrase as a palindrome while ignoring punctuation and case.

Run this module directly to see a small example.
"""

import re


def is_palindrome(text):
    normalized = re.sub(r"[^a-z0-9]", "", text.casefold())
    return normalized == normalized[::-1]


if __name__ == "__main__":
    print(is_palindrome("Never odd or even"))
