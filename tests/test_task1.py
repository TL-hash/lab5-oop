import math
import pytest
from lab5_oop.tasks.task1 import divide, check_types

def test_divide_function():
    assert divide(10.0, 4.0) == 2.5
    assert divide(9.0, 3.0) == 3.0

def test_check_types_success(capsys):
    result = check_types(divide, 10.0, 4.0)
    captured = capsys.readouterr().out
    assert result is True
    assert "совпадает" in captured
    assert "Итог: типы соответствуют аннотациям" in captured

def test_check_types_failure(capsys):
    result = check_types(divide, 10, 4)
    captured = capsys.readouterr().out
    assert result is False
    assert "не совпадает" in captured
    assert "Итог: есть несоответствия между типами и аннотациями" in captured