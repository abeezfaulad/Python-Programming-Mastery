"""Calculate shortest paths in a graph with non-negative edge weights.

Run this module directly to see a small example.
"""

import heapq


def shortest_paths(graph, start):
    distances = {start: 0}
    queue = [(0, start)]
    while queue:
        distance, node = heapq.heappop(queue)
        if distance != distances[node]:
            continue
        for neighbor, weight in graph.get(node, []):
            if weight < 0:
                raise ValueError("edge weights must be non-negative")
            candidate = distance + weight
            if candidate < distances.get(neighbor, float("inf")):
                distances[neighbor] = candidate
                heapq.heappush(queue, (candidate, neighbor))
    return distances


if __name__ == "__main__":
    print(shortest_paths({"A": [("B", 4), ("C", 1)], "C": [("B", 2)], "B": []}, "A"))
