"""Manage a small library catalog with unique identifiers and title search."""


class Catalog:
    """In-memory book catalog keyed by unique identifier."""

    def __init__(self):
        self._books = {}

    def add(self, identifier: str, title: str) -> None:
        """Add a book after validating its identifier and title."""
        if (
            not isinstance(identifier, str)
            or not identifier.strip()
            or not isinstance(title, str)
            or not title.strip()
        ):
            raise ValueError("identifier and title are required")
        if identifier in self._books:
            raise KeyError(identifier)
        self._books[identifier] = title.strip()

    def search(self, query: str) -> dict:
        """Return books whose titles contain query, case-insensitively."""
        needle = query.casefold()
        return {
            key: title
            for key, title in self._books.items()
            if needle in title.casefold()
        }

    def remove(self, identifier: str) -> str:
        """Remove and return a book title."""
        return self._books.pop(identifier)


if __name__ == "__main__":
    catalog = Catalog()
    catalog.add("9780001", "Python Algorithms")
    print(catalog.search("python"))
