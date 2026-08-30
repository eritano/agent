# Agent Python Project

A Python project created in the `eritano/agent` repository.

## Structure

- `main.py` – Entry point with greeting and calculation functions
- `src/core.py` – Core module containing mathematical operations
- `src/math.py` – Mathematical utilities (add, subtract, multiply, divide)
- `pyproject.toml` – Project configuration and build settings

## Usage

```python
from main import greet, calculate_sum

print(greet("World"))          # Hello, World!
print(calculate_sum(2, 3))     # 5
```

## Functions

- `greet(name)` – Returns a personalized greeting
- `compute(x, y)` – Adds two numbers
- `add(a, b)` – Adds two numbers
- `subtract(a, b)` – Subtracts b from a
- `multiply(a, b)` – Multiplies two numbers
- `divide(a, b)` – Divides a by b (raises ValueError if b is zero)
