"""Implement a stack with explicit empty-stack errors."""


class Stack:
    def __init__(self) -> None:
        self._items: list[object] = []

    def push(self, item: object) -> None:
        self._items.append(item)

    def pop(self) -> object:
        if not self._items:
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self) -> object:
        if not self._items:
            raise IndexError("peek at empty stack")
        return self._items[-1]

    def __len__(self) -> int:
        return len(self._items)


if __name__ == "__main__":
    stack = Stack()
    for item in (10, 20, 30):
        stack.push(item)
    print(stack.peek(), stack.pop(), len(stack))
