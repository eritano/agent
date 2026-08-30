"""Tests for the core module."""

import pytest
from src.core import compute


def test_compute_addition():
    assert compute(2, 3) == 5
    assert compute(-1, 1) == 0
    assert compute(0, 0) == 0


def test_compute_subtraction():
    assert compute(5, 3) == 2
    assert compute(0, 5) == -5


def test_compute_multiplication():
    assert compute(4, 3) == 12
    assert compute(-2, 3) == -6


def test_compute_division():
    assert compute(10, 2) == 5.0
    assert compute(7, 2) == 3.5


def test_division_by_zero():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        compute(5, 0)
