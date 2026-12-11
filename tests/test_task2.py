import pytest
from lab5_oop.tasks.task2 import Stack


def test_stack_is_empty():
    s = Stack()
    assert s.is_empty() is True


def test_stack_push_pop():
    s = Stack()
    s.push(1)
    s.push(2)
    s.push(3)

    assert s.is_empty() is False
    assert s.pop() == 3
    assert s.pop() == 2
    assert s.pop() == 1
    assert s.is_empty() is True


def test_stack_pop_empty():
    s = Stack()
    with pytest.raises(IndexError, match="Стек пуст"):
        s.pop()


def test_stack_generic_types():
    int_stack = Stack[int]()
    int_stack.push(10)
    assert int_stack.pop() == 10

    str_stack = Stack[str]()
    str_stack.push("hello")
    assert str_stack.pop() == "hello"