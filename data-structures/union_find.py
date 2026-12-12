"""Disjoint-set union with path compression and union by size."""


class DisjointSet:
    """Track disjoint groups of hashable items."""

    def __init__(self, items):
        self.parent = {item: item for item in items}
        self.size = {item: 1 for item in self.parent}

    def find(self, item):
        """Return the representative for item."""
        if item not in self.parent:
            raise KeyError(item)
        if self.parent[item] != item:
            self.parent[item] = self.find(self.parent[item])
        return self.parent[item]

    def union(self, first, second) -> bool:
        """Merge two groups; return False if already connected."""
        left, right = self.find(first), self.find(second)
        if left == right:
            return False
        if self.size[left] < self.size[right]:
            left, right = right, left
        self.parent[right] = left
        self.size[left] += self.size[right]
        return True


if __name__ == "__main__":
    sets = DisjointSet(["north", "south", "east"])
    sets.union("north", "south")
    print(sets.find("north") == sets.find("south"))
