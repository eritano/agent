"""Core module for the Python project."""

from .math import add, subtract, multiply, divide


def compute(x: float, y: float) -> float:
    """Perform arithmetic operations on x and y.
    
    Args:
        x: First operand.
        y: Second operand.
        
    Returns:
        Result of x + y.
    """
    return add(x, y)
