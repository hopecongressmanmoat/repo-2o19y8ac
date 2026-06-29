"""Comprehensive tests for the data_structures module."""

import pytest

from src.mathlib.data_structures import LinkedList, Queue, Stack


class TestStack:
    def test_push_and_pop(self):
        s = Stack()
        s.push(1)
        s.push(2)
        assert s.pop() == 2
        assert s.pop() == 1

    def test_peek(self):
        s = Stack()
        s.push(42)
        assert s.peek() == 42
        assert s.size() == 1

    def test_is_empty(self):
        s = Stack()
        assert s.is_empty() is True
        s.push(1)
        assert s.is_empty() is False

    def test_size(self):
        s = Stack()
        assert s.size() == 0
        s.push("a")
        s.push("b")
        assert s.size() == 2

    def test_pop_empty_raises(self):
        s = Stack()
        with pytest.raises(IndexError, match="empty stack"):
            s.pop()

    def test_peek_empty_raises(self):
        s = Stack()
        with pytest.raises(IndexError, match="empty stack"):
            s.peek()


class TestQueue:
    def test_enqueue_and_dequeue(self):
        q = Queue()
        q.enqueue("a")
        q.enqueue("b")
        assert q.dequeue() == "a"
        assert q.dequeue() == "b"

    def test_front(self):
        q = Queue()
        q.enqueue(10)
        assert q.front() == 10
        assert q.size() == 1

    def test_is_empty(self):
        q = Queue()
        assert q.is_empty() is True
        q.enqueue(1)
        assert q.is_empty() is False

    def test_size(self):
        q = Queue()
        assert q.size() == 0
        q.enqueue(1)
        q.enqueue(2)
        q.enqueue(3)
        assert q.size() == 3

    def test_dequeue_empty_raises(self):
        q = Queue()
        with pytest.raises(IndexError, match="empty queue"):
            q.dequeue()

    def test_front_empty_raises(self):
        q = Queue()
        with pytest.raises(IndexError, match="empty queue"):
            q.front()


class TestLinkedList:
    def test_append(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.to_list() == [1, 2, 3]

    def test_prepend(self):
        ll = LinkedList()
        ll.prepend(1)
        ll.prepend(2)
        assert ll.to_list() == [2, 1]

    def test_delete_head(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.delete(1)
        assert ll.to_list() == [2]

    def test_delete_middle(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        ll.delete(2)
        assert ll.to_list() == [1, 3]

    def test_delete_tail(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.delete(2)
        assert ll.to_list() == [1]

    def test_delete_not_found_empty(self):
        ll = LinkedList()
        with pytest.raises(ValueError, match="not found"):
            ll.delete(1)

    def test_delete_not_found_nonempty(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        with pytest.raises(ValueError, match="not found"):
            ll.delete(99)

    def test_find(self):
        ll = LinkedList()
        ll.append(10)
        ll.append(20)
        assert ll.find(10) is True
        assert ll.find(99) is False

    def test_find_empty(self):
        ll = LinkedList()
        assert ll.find(1) is False

    def test_size(self):
        ll = LinkedList()
        assert ll.size() == 0
        ll.append(1)
        assert ll.size() == 1
        ll.delete(1)
        assert ll.size() == 0

    def test_is_empty(self):
        ll = LinkedList()
        assert ll.is_empty() is True
        ll.append(1)
        assert ll.is_empty() is False

    def test_to_list_empty(self):
        ll = LinkedList()
        assert ll.to_list() == []
