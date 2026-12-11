"""Implement a stable priority queue that preserves insertion order for ties.

Run this module directly to see a small example.
"""

import heapq
import itertools

class PriorityQueue:
    def __init__(self):
        self._heap = []
        self._sequence = itertools.count()

    def push(self, priority, item):
        heapq.heappush(self._heap, (priority, next(self._sequence), item))

    def pop(self):
        if not self._heap:
            raise IndexError('priority queue is empty')
        return heapq.heappop(self._heap)[2]

    def __len__(self):
        return len(self._heap)


if __name__ == "__main__":
    print(queue = PriorityQueue(); queue.push(1, 'urgent'); queue.push(2, 'normal'); queue.pop())
