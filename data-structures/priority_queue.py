"""A stable priority queue that preserves insertion order for ties."""

import heapq
import itertools


class PriorityQueue:
    """Pop the lowest-priority-number item first, stably."""

    def __init__(self):
        self._heap = []
        self._sequence = itertools.count()

    def push(self, priority, item) -> None:
        """Add an item with a comparable priority."""
        heapq.heappush(self._heap, (priority, next(self._sequence), item))

    def pop(self):
        """Remove and return the next item."""
        if not self._heap:
            raise IndexError("priority queue is empty")
        return heapq.heappop(self._heap)[2]

    def __len__(self):
        return len(self._heap)


if __name__ == "__main__":
    queue = PriorityQueue()
    queue.push(1, "urgent")
    queue.push(2, "normal")
    print(queue.pop())
