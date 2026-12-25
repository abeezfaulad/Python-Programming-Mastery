"""Order project tasks from prerequisite relationships and detect cycles.

Run this module directly to see a small example.
"""

from collections import defaultdict, deque


def task_order(dependencies):
    nodes = set(dependencies)
    followers = defaultdict(list)
    indegree = {node: 0 for node in nodes}
    for task, prerequisites in dependencies.items():
        for prerequisite in prerequisites:
            nodes.add(prerequisite)
            indegree.setdefault(prerequisite, 0)
            followers[prerequisite].append(task)
            indegree[task] += 1
    queue = deque(sorted(node for node in nodes if indegree[node] == 0))
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for following in followers[node]:
            indegree[following] -= 1
            if indegree[following] == 0:
                queue.append(following)
    if len(order) != len(nodes):
        raise ValueError("dependency cycle detected")
    return order


if __name__ == "__main__":
    print(task_order({"design": [], "build": ["design"], "test": ["build"]}))
