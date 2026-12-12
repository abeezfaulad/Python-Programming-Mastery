"""Implement a prefix trie with insertion and exact lookup."""


class Trie:
    """Case-insensitive trie for words."""

    END = ""

    def __init__(self):
        self.root = {}

    def insert(self, word: str) -> None:
        """Insert a word into the trie."""
        if not isinstance(word, str) or not word:
            raise ValueError("word must be a non-empty string")
        node = self.root
        for char in word.casefold():
            node = node.setdefault(char, {})
        node[self.END] = True

    def contains(self, word: str) -> bool:
        """Return whether a complete word is stored."""
        node = self.root
        for char in word.casefold():
            if char not in node:
                return False
            node = node[char]
        return self.END in node

    def has_prefix(self, prefix: str) -> bool:
        """Return whether any stored word begins with prefix."""
        node = self.root
        for char in prefix.casefold():
            if char not in node:
                return False
            node = node[char]
        return True


if __name__ == "__main__":
    trie = Trie()
    trie.insert("python")
    print(trie.has_prefix("py"))
