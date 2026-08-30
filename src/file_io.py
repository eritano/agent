"""File I/O utilities for reading and writing configuration and data files."""

import json
import yaml
import os
from pathlib import Path
from typing import Any, Dict, Optional, Union


def read_json(filepath: str) -> Dict[str, Any]:
    """Read and parse a JSON file.
    
    Args:
        filepath: Path to the JSON file.
        
    Returns:
        Parsed JSON content as a dictionary.
        
    Raises:
        FileNotFoundError: If the file does not exist.
        json.JSONDecodeError: If the file is not valid JSON.
    """
    with open(filepath, 'r') as f:
        return json.load(f)


def write_json(filepath: str, data: Dict[str, Any], indent: int = 2) -> None:
    """Write data to a JSON file.
    
    Args:
        filepath: Path to write the JSON file.
        data: Dictionary to serialize.
        indent: Number of spaces for indentation.
    """
    Path(filepath).parent.mkdir(parents=True, exist_ok=True)
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=indent)


def read_yaml(filepath: str) -> Dict[str, Any]:
    """Read and parse a YAML file.
    
    Args:
        filepath: Path to the YAML file.
        
    Returns:
        Parsed YAML content as a dictionary.
        
    Raises:
        FileNotFoundError: If the file does not exist.
        yaml.YAMLError: If the file is not valid YAML.
    """
    with open(filepath, 'r') as f:
        return yaml.safe_load(f)


def write_yaml(filepath: str, data: Dict[str, Any]) -> None:
    """Write data to a YAML file.
    
    Args:
        filepath: Path to write the YAML file.
        data: Dictionary to serialize.
    """
    Path(filepath).parent.mkdir(parents=True, exist_ok=True)
    with open(filepath, 'w') as f:
        yaml.dump(data, f, default_flow_style=False)


def read_file(filepath: str) -> str:
    """Read text content from a file.
    
    Args:
        filepath: Path to the file.
        
    Returns:
        File content as a string.
    """
    with open(filepath, 'r') as f:
        return f.read()


def write_file(filepath: str, content: str) -> None:
    """Write text content to a file.
    
    Args:
        filepath: Path to write the file.
        content: String content to write.
    """
    Path(filepath).parent.mkdir(parents=True, exist_ok=True)
    with open(filepath, 'w') as f:
        f.write(content)


def file_exists(filepath: str) -> bool:
    """Check if a file exists.
    
    Args:
        filepath: Path to check.
        
    Returns:
        True if the file exists, False otherwise.
    """
    return Path(filepath).exists()


def get_file_size(filepath: str) -> int:
    """Get the size of a file in bytes.
    
    Args:
        filepath: Path to the file.
        
    Returns:
        File size in bytes.
        
    Raises:
        FileNotFoundError: If the file does not exist.
    """
    return Path(filepath).stat().st_size
