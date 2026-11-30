"""Tests for SortedList.count method focusing on unchecked lines."""
from sortedcontainers import SortedList

def test_count_value_at_start():
    """Test count for value at the beginning of list."""
    sl = SortedList([1, 1, 2, 3])
    assert sl.count(1) == 2
    assert sl.count(2) == 1
    assert sl.count(3) == 1

def test_count_value_at_end():
    """Test count for value at the end of list."""
    sl = SortedList([1, 2, 3, 4, 4, 4])
    assert sl.count(4) == 3
    assert sl.count(3) == 1

def test_count_single_element():
    """Test count on single element list."""
    sl = SortedList([5])
    assert sl.count(5) == 1
    assert sl.count(1) == 0
    assert sl.count(10) == 0

def test_count_all_same_value():
    """Test count when all elements are the same."""
    sl = SortedList([7, 7, 7, 7])
    assert sl.count(7) == 4
    assert sl.count(1) == 0

def test_count_with_duplicates():
    """Test count with various duplicate patterns."""
    sl = SortedList([1, 2, 2, 3, 3, 3, 4, 4, 4, 4])
    assert sl.count(1) == 1
    assert sl.count(2) == 2
    assert sl.count(3) == 3
    assert sl.count(4) == 4
    assert sl.count(5) == 0

def test_count_after_add():
    """Test count after adding elements."""
    sl = SortedList([1, 3])
    sl.add(2)
    sl.add(2)
    assert sl.count(2) == 2
    assert sl.count(1) == 1
    assert sl.count(3) == 1

def test_count_after_update():
    """Test count after updating with multiple values."""
    sl = SortedList([1, 5])
    sl.update([2, 2, 3, 3, 3])
    assert sl.count(2) == 2
    assert sl.count(3) == 3
    assert sl.count(1) == 1
    assert sl.count(5) == 1
