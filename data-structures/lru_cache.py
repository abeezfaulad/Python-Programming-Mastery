"""Implement a bounded least-recently-used cache.

Run this module directly to see a small example.
"""

from collections import OrderedDict


class LRUCache:
    """A fixed-capacity cache that evicts the least recently used item."""

    def __init__(self, capacity: int):
        if not isinstance(capacity, int) or isinstance(capacity, bool) or capacity <= 0:
            raise ValueError("capacity must be a positive integer")
        self.capacity = capacity
        self._items = OrderedDict()

    def get(self, key, default=None):
        """Return a value and mark its key as recently used."""
        if key not in self._items:
            return default
        self._items.move_to_end(key)
        return self._items[key]

    def put(self, key, value) -> None:
        """Insert or replace a value, evicting the oldest item if needed."""
        self._items[key] = value
        self._items.move_to_end(key)
        if len(self._items) > self.capacity:
            self._items.popitem(last=False)


if __name__ == "__main__":
    cache = LRUCache(2)
    cache.put("a", 1)
    print(cache.get("a"))
