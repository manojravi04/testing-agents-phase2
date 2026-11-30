import pytest
from sortedcontainers import SortedList

def test_count_single_value():
    """Test count with a single value in the list."""
    sl = SortedList([1])
    assert sl.count(1) == 1
    assert sl.count(2) == 0

def test_count_multiple_duplicates():
    """Test count with multiple duplicate values - from documentation example.
    
    Documentation example: SortedList([1, 2, 2, 3, 3, 3, 4, 4, 4, 4]).count(3) == 3
    """
    sl = SortedList([1, 2, 2, 3, 3, 3, 4, 4, 4, 4])
    assert sl.count(1) == 1
    assert sl.count(2) == 2
    assert sl.count(3) == 3
    assert sl.count(4) == 4

def test_count_zero_duplicates():
    """Test count when value appears zero times."""
    sl = SortedList([1, 2, 3])
    assert sl.count(0) == 0
    assert sl.count(1) == 1
    assert sl.count(2) == 1
    assert sl.count(3) == 1
    assert sl.count(4) == 0

def test_count_after_add():
    """Test count after adding values via add method."""
    sl = SortedList()
    sl.add(1)
    sl.add(1)
    sl.add(1)
    sl.add(2)
    sl.add(2)
    assert sl.count(1) == 3
    assert sl.count(2) == 2
    assert sl.count(3) == 0

def test_count_after_update():
    """Test count after updating with multiple values."""
    sl = SortedList()
    sl.update([1, 2, 3, 1, 2, 1])
    assert sl.count(1) == 3
    assert sl.count(2) == 2
    assert sl.count(3) == 1

def test_count_boundary_values():
    """Test count at boundary positions - minimum and maximum values."""
    sl = SortedList([1, 2, 3, 4, 5])
    assert sl.count(0) == 0
    assert sl.count(1) == 1
    assert sl.count(5) == 1
    assert sl.count(6) == 0
