"""Tests for SortedList.__contains__ to detect bugs in the implementation."""

import pytest
from sortedcontainers.sortedlist import SortedList




def test_contains_value_present():
    """Return True when value is in the sorted list.
    
    From docstring example:
    >>> sl = SortedList([1, 2, 3, 4, 5])
    >>> 3 in sl
    True
    """
    sl = SortedList([1, 2, 3, 4, 5])
    assert 3 in sl




def test_contains_first_element():
    """Return True for the first element in the list."""
    sl = SortedList([1, 2, 3])
    assert 1 in sl


def test_contains_last_element():
    """Return True for the last element in the list."""
    sl = SortedList([1, 2, 3])
    assert 3 in sl


def test_contains_duplicates():
    """Return True when value appears multiple times."""
    sl = SortedList([1, 2, 2, 3])
    assert 2 in sl


def test_contains_string_values():
    """Return True for string values in sorted list."""
    sl = SortedList(['a', 'b', 'c'])
    assert 'b' in sl


def test_contains_negative_numbers():
    """Return True for negative numbers in sorted list."""
    sl = SortedList([-3, -1, 0, 2, 5])
    assert -1 in sl


def test_contains_zero():
    """Return True when zero is in the sorted list."""
    sl = SortedList([-1, 0, 1])
    assert 0 in sl


def test_contains_after_add():
    """Return True after adding a value."""
    sl = SortedList([1, 3])
    sl.add(2)
    assert 2 in sl








def test_contains_large_list():
    """Return True for value in a larger sorted list."""
    sl = SortedList(range(1000))
    assert 500 in sl
    assert 999 in sl
    assert 0 in sl


def test_contains_via_in_operator():
    """Test that 'in' operator works correctly."""
    sl = SortedList([1, 2, 3, 4, 5])
    assert 3 in sl
    assert 10 not in sl
