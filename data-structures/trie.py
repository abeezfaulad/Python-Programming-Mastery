"""Implement a prefix trie with insertion and exact lookup.

Run this module directly to see a small example.
"""

class Trie:
    END = ''

    def __init__(self):
        self.root = {}

    def insert(self, word):
        node = self.root
        for char in word.casefold():
            node = node.setdefault(char, {})
        node[self.END] = True

    def contains(self, word):
        node = self.root
        for char in word.casefold():
            if char not in node:
                return False
            node = node[char]
        return self.END in node

    def has_prefix(self, prefix):
        node = self.root
        for char in prefix.casefold():
            if char not in node:
                return False
            node = node[char]
        return True


if __name__ == "__main__":
    print(trie = Trie(); trie.insert('python'); trie.has_prefix('py'))
