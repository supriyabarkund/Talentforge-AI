import math
import operator
from enum import Enum

from .base_tool import BaseTool

class Operation(str, Enum):
    ADD = "+"
    SUBTRACT = "-"
    MULTIPLY = "*"
    DIVIDE = "/"
    MODULUS = "%"
    POWER = "**"
    FLOOR_DIVIDE = "//"


class CalculatorTool(BaseTool):
    """Provides mathematical operations for AI agents."""
    
    SUPPORTED_ACTIONS = {
        "calculate":("calculate", ["a", "b", "operation"]),
        "square_root": ("square_root", ["number"]),
        "absolute": ("absolute", ["number"]),
        "maximum": ("maximum", ["a", "b"]),
        "minimum": ("minimum", ["a", "b"]),
        "average": ("average", ["numbers"]),
        "percentage": ("percentage", ["value", "total"]),
        "round_number": ("round_number", ["number", "digits"]),
    }
    
    OPERATORS = {
        Operation.ADD: operator.add,
        Operation.SUBTRACT: operator.sub,
        Operation.MULTIPLY: operator.mul,
        Operation.DIVIDE: operator.truediv,
        Operation.MODULUS: operator.mod,
        Operation.POWER: operator.pow,
        Operation.FLOOR_DIVIDE: operator.floordiv,
    }

    def calculate(
        self,
        a: float,
        b: float,
        operation: Operation,
    ) -> float:

        if operation not in self.OPERATORS:
            raise ValueError("Unsupported operation")

        if operation in (Operation.DIVIDE, Operation.FLOOR_DIVIDE) and b == 0:
            raise ValueError("Division by zero")
        
        return self.OPERATORS[operation](a, b)

    def square_root(self, number: float) -> float:
        if number < 0:
            raise ValueError("Cannot calculate square root of a negative number.")
        return math.sqrt(number)

    def absolute(self, number: float) -> float:
        return abs(number)

    def maximum(self, a: float, b: float) -> float:
        return max(a, b)

    def minimum(self, a: float, b: float) -> float:
        return min(a, b)

    def average(self, numbers: list[float]) -> float:
        if not numbers:
            raise ValueError("Numbers list cannot be empty.")
        return sum(numbers) / len(numbers)

    def percentage(self, value: float, total: float) -> float:
        if total == 0:
            raise ValueError("Total cannot be zero.")
        return (value / total) * 100

    def round_number(self, number: float, digits: int = 2) -> float:
        return round(number, digits)