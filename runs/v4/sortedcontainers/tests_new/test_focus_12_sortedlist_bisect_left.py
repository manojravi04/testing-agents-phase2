"""Tests for SortedList.bisect_left focusing on edge cases."""
from sortedcontainers import SortedList

def test_empty_list():
    """bisect_left on empty list should return 0 (first insertion position)."""
    sl = SortedList()
    assert sl.bisect_left(100) == 0
    assert sl.bisect_left(-100) == 0
    assert sl.bisect_left(0) == 0

def test_single_element():
    """bisect_left with single element at various positions."""
    sl = SortedList([10])
    assert sl.bisect_left(5) == 0
    assert sl.bisect_left(10) == 0
    assert sl.bisect_left(15) == 1

def test_two_elements():
    """bisect_left with two elements at boundaries."""
    sl = SortedList([10, 20])
    assert sl.bisect_left(5) == 0
    assert sl.bisect_left(10) == 0
    assert sl.bisect_left(15) == 1
    assert sl.bisect_left(20) == 1
    assert sl.bisect_left(25) == 2

def test_duplicate_values():
    """bisect_left returns position before any existing value."""
    sl = SortedList([10, 10, 10, 20])
    assert sl.bisect_left(10) == 0
    assert sl.bisect_left(15) == 3
    assert sl.bisect_left(20) == 3

def test_docstring_example():
    """Test the example from the docstring."""
    sl = SortedList([10, 11, 12, 13, 14])
    assert sl.bisect_left(12) == 2

def test_after_add():
    """bisect_left after adding elements."""
    sl = SortedList()
    sl.add(10)
    sl.add(5)
    sl.add(15)
    assert sl.bisect_left(0) == 0
    assert sl.bisect_left(5) == 0
    assert sl.bisect_left(7) == 1
    assert sl.bisect_left(10) == 1
    assert sl.bisect_left(12) == 2
    assert sl.bisect_left(15) == 2
    assert sl.bisect_left(20) == 3

def test_negative_values():
    """bisect_left with negative values."""
    sl = SortedList([-10, -5, 0, 5, 10])
    assert sl.bisect_left(-20) == 0
    assert sl.bisect_left(-15) == 0
    assert sl.bisect_left(-10) == 0
    assert sl.bisect_left(-7) == 1
    assert sl.bisect_left(0) == 2
    assert sl.bisect_left(15) == 5
