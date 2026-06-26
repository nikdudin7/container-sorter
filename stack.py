from exceptions import StackError

class Node:
    """Узел связного списка."""

    def __init__(self, value):
        self.value = value
        self.next = None
class Stack:
    """Стек (LIFO) на основе связного списка."""

    def __init__(self):
        self._top = None
        self._size = 0

    def push(self, value):
        """Добавить элемент на вершину."""
        new_node = Node(value)
        new_node.next = self._top
        self._top = new_node
        self._size += 1

    def pop(self):
        """Извлечь верхний элемент."""
        if self.is_empty():
            raise StackError("Pop from empty stack")
        val = self._top.value
        self._top = self._top.next
        self._size -= 1
        return val

    def peek(self):
        """Посмотреть верхний элемент без извлечения."""
        if self.is_empty():
            raise StackError("Peek at empty stack")
        return self._top.value

    def is_empty(self):
        """Проверить, пуст ли стек."""
        return self._top is None

    def size(self):
        """Получить размер стека."""
        return self._size

    def get_all(self):
        """Получить все элементы снизу вверх."""
        res = []
        cur = self._top
        while cur:
            res.append(cur.value)
            cur = cur.next
        return list(reversed(res))

    def __len__(self):
        return self._size

