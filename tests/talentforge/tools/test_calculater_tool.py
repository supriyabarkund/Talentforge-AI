import pytest

from talentforge.tools.calculator_tool import (
    CalculatorTool,
    Operation,
)

@pytest.fixture
def calculator():
    return CalculatorTool()

def test_add(calculator):
    assert calculator.calculate(10, 5, Operation.ADD) == 15


def test_subtract(calculator):
    assert calculator.calculate(10, 5, Operation.SUBTRACT) == 5


def test_multiply(calculator):
    assert calculator.calculate(10, 5, Operation.MULTIPLY) == 50


def test_divide(calculator):
    assert calculator.calculate(10, 5, Operation.DIVIDE) == 2


def test_modulus(calculator):
    assert calculator.calculate(10, 3, Operation.MODULUS) == 1


def test_power(calculator):
    assert calculator.calculate(2, 5, Operation.POWER) == 32


def test_floor_division(calculator):
    assert calculator.calculate(10, 3, Operation.FLOOR_DIVIDE) == 3


def test_division_by_zero(calculator):
    with pytest.raises(ValueError):
        calculator.calculate(10, 0, Operation.DIVIDE)


def test_square_root(calculator):
    assert calculator.square_root(25) == 5


def test_square_root_negative(calculator):
    with pytest.raises(ValueError):
        calculator.square_root(-4)


def test_absolute(calculator):
    assert calculator.absolute(-50) == 50


def test_maximum(calculator):
    assert calculator.maximum(10, 25) == 25


def test_minimum(calculator):
    assert calculator.minimum(10, 25) == 10


def test_average(calculator):
    assert calculator.average([10, 20, 30]) == 20


def test_average_empty_list(calculator):
    with pytest.raises(ValueError):
        calculator.average([])


def test_percentage(calculator):
    assert calculator.percentage(45, 60) == 75


def test_percentage_zero_total(calculator):
    with pytest.raises(ValueError):
        calculator.percentage(50, 0)


def test_round_number(calculator):
    assert calculator.round_number(3.14159265, 3) == 3.142