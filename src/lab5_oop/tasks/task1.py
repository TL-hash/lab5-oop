#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Задание 1 (Вариант 7).

Проверка типов через inspect.signature.
Определите функцию:
def divide(a: float, b: float) -> float:
    return a / b
С помощью inspect.signature() получите информацию о параметрах функции
и сравните аннотации с реальными типами. Выведите сообщение о результатах
проверки.
"""

import inspect


def divide(a: float, b: float) -> float:
    return a / b


def check_types(func, *args):
    sig = inspect.signature(func)
    params = list(sig.parameters.values())
    all_ok = True

    print(f"Проверка функции {func.__name__}{sig}")

    for param, value in zip(params, args):
        expected = param.annotation
        actual = type(value)
        if isinstance(value, expected):
            print(f"  Параметр {param.name}: ожидается {expected.__name__}, "
                  f"получено {actual.__name__} - совпадает")
        else:
            print(f"  Параметр {param.name}: ожидается {expected.__name__}, "
                  f"получено {actual.__name__} - не совпадает")
            all_ok = False

    result = func(*args)
    expected = sig.return_annotation
    actual = type(result)
    if isinstance(result, expected):
        print(f"  Результат {result}: ожидается {expected.__name__}, "
              f"получено {actual.__name__} - совпадает")
    else:
        print(f"  Результат {result}: ожидается {expected.__name__}, "
              f"получено {actual.__name__} - не совпадает")
        all_ok = False

    if all_ok:
        print("Итог: типы соответствуют аннотациям")
    else:
        print("Итог: есть несоответствия между типами и аннотациями")
    return all_ok


if __name__ == '__main__':
    sig = inspect.signature(divide)
    print("Сигнатура:", sig)
    for name, param in sig.parameters.items():
        print("Параметр", name, "- аннотация:", param.annotation.__name__)
    print("Возвращаемое значение - аннотация:", sig.return_annotation.__name__)
    print()

    check_types(divide, 10.0, 4.0)
    print()

    #аргументы типа int вместо float
    check_types(divide, 10, 4)