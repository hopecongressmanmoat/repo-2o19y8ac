"""Custom data structure implementations."""


class Stack:
    """A simple stack (LIFO) implementation."""

    def __init__(self):
        self._items = []

    def push(self, item):
        """Push an item onto the stack."""
        self._items.append(item)

    def pop(self):
        """Remove and return the top item. Raises IndexError if empty."""
        if self.is_empty():
            raise IndexError("Pop from an empty stack")
        return self._items.pop()

    def peek(self):
        """Return the top item without removing it. Raises IndexError if empty."""
        if self.is_empty():
            raise IndexError("Peek at an empty stack")
        return self._items[-1]

    def is_empty(self):
        """Return True if the stack is empty."""
        return len(self._items) == 0

    def size(self):
        """Return the number of items in the stack."""
        return len(self._items)


class Queue:
    """A simple queue (FIFO) implementation."""

    def __init__(self):
        self._items = []

    def enqueue(self, item):
        """Add an item to the back of the queue."""
        self._items.append(item)

    def dequeue(self):
        """Remove and return the front item. Raises IndexError if empty."""
        if self.is_empty():
            raise IndexError("Dequeue from an empty queue")
        return self._items.pop(0)

    def front(self):
        """Return the front item without removing it. Raises IndexError if empty."""
        if self.is_empty():
            raise IndexError("Front of an empty queue")
        return self._items[0]

    def is_empty(self):
        """Return True if the queue is empty."""
        return len(self._items) == 0

    def size(self):
        """Return the number of items in the queue."""
        return len(self._items)


class LinkedListNode:
    """A node in a singly linked list."""

    def __init__(self, value, next_node=None):
        self.value = value
        self.next_node = next_node


class LinkedList:
    """A singly linked list implementation."""

    def __init__(self):
        self.head = None
        self._size = 0

    def prepend(self, value):
        """Insert a value at the beginning of the list."""
        self.head = LinkedListNode(value, self.head)
        self._size += 1

    def append(self, value):
        """Insert a value at the end of the list."""
        new_node = LinkedListNode(value)
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next_node is not None:
                current = current.next_node
            current.next_node = new_node
        self._size += 1

    def delete(self, value):
        """Delete the first occurrence of value. Raises ValueError if not found."""
        if self.head is None:
            raise ValueError(f"Value {value} not found in list")
        if self.head.value == value:
            self.head = self.head.next_node
            self._size -= 1
            return
        current = self.head
        while current.next_node is not None:
            if current.next_node.value == value:
                current.next_node = current.next_node.next_node
                self._size -= 1
                return
            current = current.next_node
        raise ValueError(f"Value {value} not found in list")

    def find(self, value):
        """Return True if value exists in the list."""
        current = self.head
        while current is not None:
            if current.value == value:
                return True
            current = current.next_node
        return False

    def to_list(self):
        """Convert the linked list to a Python list."""
        result = []
        current = self.head
        while current is not None:
            result.append(current.value)
            current = current.next_node
        return result

    def size(self):
        """Return the number of elements."""
        return self._size

    def is_empty(self):
        """Return True if the list is empty."""
        return self._size == 0
