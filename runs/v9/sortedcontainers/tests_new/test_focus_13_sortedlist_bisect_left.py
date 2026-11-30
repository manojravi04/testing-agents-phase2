"""Tests for SortedList.bisect_left focusing on unchecked lines."""
from sortedcontainers import SortedList

def test_bisect_left_empty_list_zero():
    """Test bisect_left on empty list with value 0.
    
    For an empty list, any value should have insertion point at 0.
    """
    sl = SortedList()
    assert sl.bisect_left(0) == 0

def test_bisect_left_single_element():
    """Test bisect_left with single element list.
    
    Docstring: "If value is already present, insertion point is before any existing values."
    """
    sl = SortedList([5])
    assert sl.bisect_left(5) == 0
    assert sl.bisect_left(4) == 0
    assert sl.bisect_left(6) == 1

def test_bisect_left_boundary_at_end():
    """Test bisect_left when value is greater than all elements.
    
    For value larger than all elements, should return len(list).
    """
    sl = SortedList([1, 2, 3, 4, 5])
    assert sl.bisect_left(10) == 5
    assert sl.bisect_left(6) == 5
    assert sl.bisect_left(100) == 5

def test_bisect_left_boundary_at_start():
    """Test bisect_left when value is smaller than all elements.
    
    For value smaller than all elements, should return 0.
    """
    sl = SortedList([1, 2, 3, 4, 5])
    assert sl.bisect_left(0) == 0
    assert sl.bisect_left(-100) == 0
    assert sl.bisect_left(0.5) == 0

def test_bisect_left_after_add():
    """Test bisect_left after adding elements.
    
    Test state after operations.
    """
    sl = SortedList()
    sl.add(10)
    assert sl.bisect_left(5) == 0
    assert sl.bisect_left(10) == 0
    assert sl.bisect_left(15) == 1
    sl.add(5)
    assert sl.bisect_left(5) == 0
    assert sl.bisect_left(10) == 1
    sl.add(7)
    assert sl.bisect_left(7) == 1
    assert list(sl) == [5, 7, 10]

def test_bisect_left_values_at_boundary():
    """Test bisect_left with values exactly at boundaries.
    
    Test: value equals first element, equals last element.
    """
    sl = SortedList([10, 20, 30, 40, 50])
    assert sl.bisect_left(10) == 0
    assert sl.bisect_left(50) == 4
    assert sl.bisect_left(20) == 1
