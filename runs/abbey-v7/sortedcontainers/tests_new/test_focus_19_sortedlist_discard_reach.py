"""Tests for SortedList.discard focusing on reaching unchecked lines."""
from sortedcontainers import SortedList

def test_discard_with_duplicate_values():
    """Test discard removes one instance from list with duplicates."""
    sl = SortedList([1, 2, 2, 2, 3])
    sl.discard(2)
    assert list(sl) == [1, 2, 2, 3]

def test_discard_all_duplicates():
    """Test discard removes all instances when value is the only element."""
    sl = SortedList([2, 2, 2])
    sl.discard(2)
    assert list(sl) == []

def test_discard_first_and_last():
    """Test discard at boundaries of list."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(1)
    sl.discard(5)
    assert list(sl) == [2, 3, 4]

def test_discard_middle_element():
    """Test discard removes element from middle of list."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(3)
    assert list(sl) == [1, 2, 4, 5]

def test_discard_nonexistent_value():
    """Test discard does nothing when value is not in list."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(10)
    assert list(sl) == [1, 2, 3, 4, 5]

def test_discard_after_add():
    """Test discard works correctly after adding values."""
    sl = SortedList()
    sl.add(1)
    sl.add(2)
    sl.add(3)
    sl.discard(2)
    assert list(sl) == [1, 3]
