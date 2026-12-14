"""industrial engineering dependency order: topologically order prerequisites and detect cycles.""" 
from __future__ import annotations
import json
import math
import re
import statistics
import sys
from collections import Counter, defaultdict, deque


DOMAIN = "industrial_engineering"
PROJECT = "dependency_order"


def run(data: dict) -> dict:
    """Run the industrial engineering dependency order analysis on a JSON-compatible mapping."""
    if not isinstance(data, dict):
        raise TypeError("data must be a dictionary")
    graph = {str(k): [str(v) for v in vals] for k, vals in data.get("dependencies", {}).items()}
        nodes = set(graph)
        for vals in graph.values(): nodes.update(vals)
        indegree = {node: 0 for node in nodes}
        followers = defaultdict(list)
        for node, prereqs in graph.items():
            for prereq in prereqs:
                followers[prereq].append(node); indegree[node] += 1
        ready = deque(sorted(n for n,d in indegree.items() if d == 0)); order = []
        while ready:
            node = ready.popleft(); order.append(node)
            for nxt in sorted(followers[node]):
                indegree[nxt] -= 1
                if indegree[nxt] == 0: ready.append(nxt)
        result = {"order": order, "has_cycle": len(order) != len(nodes), "blocked": sorted(nodes-set(order))}
    return {"domain": DOMAIN, "project": PROJECT, "result": result}


def main() -> None:
    payload = json.load(sys.stdin) if not sys.stdin.isatty() else {}
    print(json.dumps(run(payload), indent=2, default=str))


if __name__ == "__main__":
    main()
