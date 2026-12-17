import pytest

from app.calculator import calculate


@pytest.mark.parametrize("expression, expected", [
    ("10+5", 15),
    ("20-8", 12),
    ("6*4", 24),
    ("20/5", 4),
    ("10+2*3", 16),
    ("(10+5)*2", 30),
    ("50%*200", 100),
    ("10/2+5", 10),
    ("-10+20", 10),
    ("2**3", 8),
])


def test_calculations(expression, expected):
    assert calculate(expression) == expected


def test_division_by_zero():
    with pytest.raises(ValueError, match="divide by zero"):
        calculate("10/0")


@pytest.mark.parametrize("expression", [
    "10+",
    "abc",
    "import os",
    "__import__('os')",
    "10**1000",
    "",
])


def test_invalid_expressions(expression):
    with pytest.raises(ValueError):
        calculate(expression)
