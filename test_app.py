import pytest
from app import add, divide, minus


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0


def test_divide():
    assert divide(10, 2) == 5.0
    with pytest.raises(ValueError):
        divide(10, 0)


def test_minus():
    assert minus(10, 2) == 8
    assert minus(-1, 1) == -2
