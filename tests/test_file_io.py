"""Tests for the file I/O utilities module."""

import json
import os
import tempfile
import pytest
from src.file_io import (
    read_json, write_json, read_yaml, write_yaml,
    read_file, write_file, file_exists, get_file_size
)


class TestJSONIO:
    """Tests for JSON file operations."""
    
    def test_write_and_read_json(self, tmp_path):
        filepath = str(tmp_path / "test.json")
        data = {"name": "agent", "version": 1, "features": ["math", "config"]}
        write_json(filepath, data)
        assert file_exists(filepath)
        result = read_json(filepath)
        assert result == data
    
    def test_read_json_nonexistent(self, tmp_path):
        with pytest.raises(FileNotFoundError):
            read_json(str(tmp_path / "nonexistent.json"))
    
    def test_write_json_creates_nested_dirs(self, tmp_path):
        filepath = str(tmp_path / "nested" / "dir" / "test.json")
        write_json(filepath, {"test": True})
        assert file_exists(filepath)


class TestYAMLIO:
    """Tests for YAML file operations."""
    
    def test_write_and_read_yaml(self, tmp_path):
        filepath = str(tmp_path / "test.yaml")
        data = {"name": "agent", "version": 1, "features": ["math", "config"]}
        write_yaml(filepath, data)
        assert file_exists(filepath)
        result = read_yaml(filepath)
        assert result == data
    
    def test_read_yaml_nonexistent(self, tmp_path):
        with pytest.raises(FileNotFoundError):
            read_yaml(str(tmp_path / "nonexistent.yaml"))


class TestFileOperations:
    """Tests for basic file operations."""
    
    def test_write_and_read_file(self, tmp_path):
        filepath = str(tmp_path / "test.txt")
        content = "Hello, Agent!"
        write_file(filepath, content)
        assert file_exists(filepath)
        result = read_file(filepath)
        assert result == content
    
    def test_file_exists_true(self, tmp_path):
        filepath = str(tmp_path / "test.txt")
        write_file(filepath, "test")
        assert file_exists(filepath) is True
    
    def test_file_exists_false(self, tmp_path):
        assert file_exists(str(tmp_path / "nonexistent.txt")) is False
    
    def test_get_file_size(self, tmp_path):
        filepath = str(tmp_path / "test.txt")
        content = "Hello, Agent!"
        write_file(filepath, content)
        assert get_file_size(filepath) == len(content)
    
    def test_get_file_size_nonexistent(self, tmp_path):
        with pytest.raises(FileNotFoundError):
            get_file_size(str(tmp_path / "nonexistent.txt"))
