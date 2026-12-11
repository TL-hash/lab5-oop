#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Задание 2 (Вариант 7).

Универсальный стек.
Создайте обобщенный класс стека с методами push, pop, is_empty.
Тип элемента должен быть параметризован с помощью TypeVar.
"""

from typing import Generic, List, TypeVar

T = TypeVar("T")


class Stack(Generic[T]):
    def __init__(self) -> None:
        self.items: List[T] = []

    def push(self, item: T) -> None:
        self.items.append(item)

    def pop(self) -> T:
        if self.is_empty():
            raise IndexError("Стек пуст")
        return self.items.pop()

    def is_empty(self) -> bool:
        return len(self.items) == 0


if __name__ == '__main__':
    int_stack: Stack[int] = Stack()
    print("Стек чисел пуст:", int_stack.is_empty())
    int_stack.push(1)
    int_stack.push(2)
    int_stack.push(3)
    print("Стек чисел пуст:", int_stack.is_empty())
    print("pop:", int_stack.pop())
    print("pop:", int_stack.pop())
    print("pop:", int_stack.pop())
    print("Стек чисел пуст:", int_stack.is_empty())

    str_stack: Stack[str] = Stack()
    str_stack.push("a")
    str_stack.push("b")
    print("pop:", str_stack.pop())
    print("Стек строк пуст:", str_stack.is_empty())
    print("pop:", str_stack.pop())
    print("Стек строк пуст:", str_stack.is_empty())