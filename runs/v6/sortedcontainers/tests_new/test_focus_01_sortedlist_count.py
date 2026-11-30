import pytest
from sortedcontainers import SortedList

def test_count_single_element():
    """Test count on single element list."""
    sl = SortedList([5])
    assert sl.count(5) == 1
    assert sl.count(3) == 0
    assert sl.count(7) == 0

def test_count_multiple_occurrences():
    """Test count with multiple occurrences of same value."""
    sl = SortedList([1, 2, 2, 3, 3, 3, 4, 4, 4, 4])
    assert sl.count(3) == 3
    assert sl.count(4) == 4
    assert sl.count(1) == 1
    assert sl.count(2) == 2

def test_count_value_not_in_list():
    """Test count when value is not in the list."""
    sl = SortedList([1, 2, 3])
    assert sl.count(5) == 0
    assert sl.count(0) == 0

def test_count_value_at_beginning():
    """Test count when value appears at the beginning."""
    sl = SortedList([1, 1, 1, 2, 3])
    assert sl.count(1) == 3
    assert sl.count(2) == 1
    assert sl.count(3) == 1

def test_count_value_at_end():
    """Test count when value appears at the end."""
    sl = SortedList([1, 2, 3, 4, 4, 4])
    assert sl.count(4) == 3
    assert sl.count(3) == 1
    assert sl.count(1) == 1

def test_count_all_same_values():
    """Test count when all values are the same."""
    sl = SortedList([5, 5, 5, 5, 5])
    assert sl.count(5) == 5
    assert sl.count(1) == 0
    assert sl.count(10) == 0

def test_count_with_duplicates_multiple_values():
    """Test count with multiple different values and their duplicates."""
    sl = SortedList([1, 1, 2, 2, 2, 3, 4, 4, 4, 4])
    assert sl.count(1) == 2
    assert sl.count(2) == 3
    assert sl.count(3) == 1
    assert sl.count(4) == 4
    assert sl.count(5) == 0
    assert sl.count(0) == 0

def test_count_after_add():
    """Test count after adding elements."""
    sl = SortedList()
    sl.add(5)
    assert sl.count(5) == 1
    sl.add(5)
    assert sl.count(5) == 2
    sl.add(3)
    assert sl.count(5) == 2
    assert sl.count(3) == 1

def test_count_after_update():
    """Test count after updating with multiple values."""
    sl = SortedList()
    sl.update([1, 1, 2, 2, 2, 3])
    assert sl.count(1) == 2
    assert sl.count(2) == 3
    assert sl.count(3) == 1
    assert sl.count(4) == 0

def test_count_zero():
    """Test count with value 0."""
    sl = SortedList([0, 0, 0, 1, 1])
    assert sl.count(0) == 3
    assert sl.count(1) == 2

def test_count_negative_values():
    """Test count with negative values."""
    sl = SortedList([-5, -5, -3, -1, 0, 0, 0])
    assert sl.count(-5) == 2
    assert sl.count(-3) == 1
    assert sl.count(-1) == 1
    assert sl.count(0) == 3
    assert sl.count(1) == 0
    assert sl.count(5) == 0
