"""Implement a FIFO queue with collections.deque."""

from collections import deque


class Queue:
    def __init__(self) -> None:
        self._items: deque[object] = deque()

    def enqueue(self, item: object) -> None:
        self._items.append(item)

    def dequeue(self) -> object:
        if not self._items:
            raise IndexError("dequeue from empty queue")
        return self._items.popleft()

    def __len__(self) -> int:
        return len(self._items)


if __name__ == "__main__":
    queue = Queue()
    for item in ("first", "second", "third"):
        queue.enqueue(item)
    print(queue.dequeue(), queue.dequeue(), len(queue))
