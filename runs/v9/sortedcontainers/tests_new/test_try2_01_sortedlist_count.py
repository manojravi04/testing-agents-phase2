"""Tests for SortedList.count method focusing on unchecked lines."""
from sortedcontainers import SortedList

def test_count_with_negative_values():
    """Test count with negative values - exercises empty list path."""
    sl = SortedList([-10, -5, -5, 0, 5, 5, 5, 10])
    assert sl.count(-5) == 2
    assert sl.count(-10) == 1
    assert sl.count(5) == 3
    assert sl.count(10) == 1
    assert sl.count(-100) == 0
    assert sl.count(100) == 0

def test_count_after_clear():
    """Test count after clearing the list - exercises empty _maxes path."""
    sl = SortedList([1, 2, 3, 3, 3, 4, 4, 4, 4])
    sl.clear()
    assert sl.count(1) == 0
    assert sl.count(3) == 0
    assert sl.count(4) == 0
    assert sl.count(100) == 0

def test_count_after_remove():
    """Test count after removing specific elements."""
    sl = SortedList([1, 2, 2, 3, 3, 3, 4, 4, 4, 4])
    sl.remove(3)
    assert sl.count(3) == 2
    sl.remove(4)
    assert sl.count(4) == 3
    assert sl.count(3) == 2

def test_count_with_floats():
    """Test count with float values."""
    sl = SortedList([1.5, 2.5, 2.5, 3.5, 3.5, 3.5])
    assert sl.count(2.5) == 2
    assert sl.count(3.5) == 3
    assert sl.count(1.5) == 1
    assert sl.count(0.0) == 0
    assert sl.count(10.0) == 0

def test_count_with_large_values():
    """Test count with large integer values."""
    sl = SortedList([1000000, 1000000, 1000000, 2000000])
    assert sl.count(1000000) == 3
    assert sl.count(2000000) == 1
    assert sl.count(1500000) == 0

def test_count_with_zero_and_one():
    """Test count with zero and one as values."""
    sl = SortedList([0, 0, 1, 1, 1, 2])
    assert sl.count(0) == 2
    assert sl.count(1) == 3
    assert sl.count(2) == 1
    assert sl.count(-1) == 0
    assert sl.count(3) == 0

def test_count_after_multiple_operations():
    """Test count after a sequence of add, remove, and clear operations."""
    sl = SortedList()
    sl.add(5)
    sl.add(5)
    sl.add(10)
    sl.add(10)
    sl.add(10)
    assert sl.count(5) == 2
    assert sl.count(10) == 3
    sl.remove(5)
    assert sl.count(5) == 1
    sl.remove(10)
    assert sl.count(10) == 2
    sl.clear()
    assert sl.count(5) == 0
    assert sl.count(10) == 0
