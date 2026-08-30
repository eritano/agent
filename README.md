# Agent Python Project

A Python project created in the `eritano/agent` repository.

## Structure

- `main.py` – Entry point with greeting and calculation functions
- `src/` – Main package containing:
  - `core.py` – Core module with compute() function
  - `math.py` – Mathematical utilities (add, subtract, multiply, divide)
  - `file_io.py` – File I/O utilities (read/write JSON, YAML, text)
  - `config.py` – Configuration manager with env var support
- `tests/` – Unit tests
- `pyproject.toml` – Project configuration and build settings

## Setup

```bash
# Install dependencies
pip install pyyaml

# Install in development mode
pip install -e .
```

## Usage

```python
# Basic functions
from main import greet, calculate_sum
print(greet("World"))          # Hello, World!
print(calculate_sum(2, 3))     # 5

# File operations
from src.file_io import read_json, write_json
write_json("config.json", {"key": "value"})
data = read_json("config.json")

# Configuration management
from src.config import ConfigManager
config = ConfigManager(
    defaults={"debug": False, "port": 8080},
    config_path="config.json"
)
print(config.get("debug"))      # False
print(config.get("port"))       # 8080

# Environment variables (prefix: AGENT_)
# Set AGENT_DEBUG=true to override
```

## Modules

- **main.py** – Greet users and calculate sums
- **src.math** – Add, subtract, multiply, divide
- **src.core** – Compute wrapper around math operations
- **src.file_io** – JSON/YAML/text file read/write utilities
- **src.config** – Configuration manager with file and environment variable support

## Configuration

Configuration loading priority (highest wins):

1. Environment variables prefixed with `AGENT_`
2. Configuration file (JSON or YAML)
3. Default values passed to ConfigManager

### Environment Variables

| Variable     | Type   | Description              |
|--------------|--------|--------------------------|
| `AGENT_*`    | Auto   | Any env var with this prefix |

Boolean, integer, float, string, and comma-separated list values are parsed automatically.

## Testing

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_math.py

# Run with verbose output
pytest -v
```

## Functions

- `greet(name)` – Returns a personalized greeting
- `calculate_sum(a, b)` – Returns the sum of two numbers
- `add(a, b)` / `subtract(a, b)` / `multiply(a, b)` / `divide(a, b)` – Math operations
- `read_json(path)` / `write_json(path, data)` – JSON file operations
- `read_yaml(path)` / `write_yaml(path, data)` – YAML file operations
- `ConfigManager` – Full-featured configuration management
