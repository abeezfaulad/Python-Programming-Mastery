"""Validate nested parentheses, square brackets, and braces.

Run this module directly to see a small example.
"""


def is_balanced(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for char in text:
        if char in "([{":
            stack.append(char)
        elif char in pairs and (not stack or stack.pop() != pairs[char]):
            return False
    return not stack


if __name__ == "__main__":
    print(is_balanced("{[()]}"))
