"""Traverse a graph breadth-first from a starting node.

Run this module directly to see a small example.
"""

from collections import deque


def breadth_first(graph, start):
    visited = {start}
    queue = deque([start])
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return order


if __name__ == "__main__":
    print(breadth_first({"A": ["B", "C"], "B": ["D"], "C": [], "D": []}, "A"))
