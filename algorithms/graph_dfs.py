"""Traverse a graph depth-first without recursion.

Run this module directly to see a small example.
"""


def depth_first(graph, start):
    visited = set()
    order = []
    stack = [start]
    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        order.append(node)
        stack.extend(reversed(graph.get(node, [])))
    return order


if __name__ == "__main__":
    print(depth_first({"A": ["B", "C"], "B": ["D"], "C": [], "D": []}, "A"))
