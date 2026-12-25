"""lexicon coverage report: a command-line utility for language engineering."""

from __future__ import annotations


def run(data):
    """Topologically order dependency nodes and report cycles."""
    graph = {str(k): set(map(str, v)) for k, v in data.get("dependencies", {}).items()}
    for deps in list(graph.values()):
        for dep in deps:
            graph.setdefault(dep, set())
    ready = sorted(k for k, v in graph.items() if not v)
    order = []
    while ready:
        node = ready.pop(0)
        order.append(node)
        for key in sorted(graph):
            if node in graph[key]:
                graph[key].remove(node)
                if not graph[key] and key not in order and key not in ready:
                    ready.append(key)
                    ready.sort()
    return {
        "order": order,
        "cycle_nodes": sorted(k for k, v in graph.items() if v),
        "has_cycle": len(order) != len(graph),
    }


def main() -> None:
    import json
    import sys

    payload = json.load(sys.stdin) if not sys.stdin.isatty() else {}
    print(json.dumps(run(payload), indent=2, default=str))


if __name__ == "__main__":
    main()
