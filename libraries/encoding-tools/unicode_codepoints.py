"""unicode codepoints utility; Python 3.11+, standard library only."""

from __future__ import annotations


def unicode_codepoints(text: str):
    """Perform unicode codepoints with explicit validation where needed."""
    return [{"character": char, "codepoint": f"U+{ord(char):04X}"} for char in text]


if __name__ == "__main__":
    print(unicode_codepoints("Aλ✓"))
