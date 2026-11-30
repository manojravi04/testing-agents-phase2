import pytest
from sortedcontainers import SortedList

def test_count_single_occurrence():
    """Test count with single occurrence of value."""
    sl = SortedList([1, 2, 3])
    assert sl.count(2) == 1

def test_count_multiple_occurrences():
    """Test count with multiple occurrences - from docstring example."""
    sl = SortedList([1, 2, 2, 3, 3, 3, 4, 4, 4, 4])
    assert sl.count(3) == 3

def test_count_zero_value():
    """Test count with zero value."""
    sl = SortedList([0, 0, 0, 1, 2])
    assert sl.count(0) == 3

def test_count_negative_value():
    """Test count with negative value."""
    sl = SortedList([-5, -3, -3, -1, 0])
    assert sl.count(-3) == 2

def test_count_after_add():
    """Test count after adding values."""
    sl = SortedList([1, 2, 3])
    sl.add(2)
    sl.add(2)
    assert sl.count(2) == 3

def test_count_after_update():
    """Test count after updating with multiple values."""
    sl = SortedList([1, 3, 5])
    sl.update([2, 2, 4])
    assert sl.count(2) == 2

def test_count_large_sortedlist():
    """Test count on large SortedList."""
    sl = SortedList(range(1000))
    assert sl.count(500) == 1
    assert sl.count(0) == 1
    assert sl.count(999) == 1

def test_count_with_key_function():
    """Test count with key function."""
    sl = SortedList([1, 2, 2, 3, 3, 3], key=lambda x: x % 2)
    assert sl.count(0) == 2
    assert sl.count(1) == 4
