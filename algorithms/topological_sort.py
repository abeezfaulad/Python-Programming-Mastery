"""Order directed acyclic graph nodes using Kahn's algorithm.

Run this module directly to see a small example.
"""

from collections import deque


def topological_sort(graph):
    nodes = set(graph)
    for neighbors in graph.values():
        nodes.update(neighbors)
    indegree = dict.fromkeys(nodes, 0)
    for neighbors in graph.values():
        for neighbor in neighbors:
            indegree[neighbor] += 1
    queue = deque(node for node in nodes if indegree[node] == 0)
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph.get(node, []):
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                queue.append(neighbor)
    if len(order) != len(nodes):
        raise ValueError("graph contains a cycle")
    return order


if __name__ == "__main__":
    print(topological_sort({"design": [], "build": ["design"], "test": ["build"]}))
