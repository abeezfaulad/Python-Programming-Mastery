"""Manage a small library catalog with unique identifiers and title search.

Run this module directly to see a small example.
"""

class Catalog:
    def __init__(self):
        self._books = {}

    def add(self, identifier, title):
        if not identifier or not title.strip():
            raise ValueError('identifier and title are required')
        if identifier in self._books:
            raise KeyError(identifier)
        self._books[identifier] = title.strip()

    def search(self, query):
        needle = query.casefold()
        return {key: title for key, title in self._books.items() if needle in title.casefold()}

    def remove(self, identifier):
        return self._books.pop(identifier)


if __name__ == "__main__":
    print(catalog = Catalog(); catalog.add('9780001', 'Python Algorithms'); catalog.search('python'))
