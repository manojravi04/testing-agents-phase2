"""Tests for SortedList.discard focusing on unchecked lines."""
from sortedcontainers import SortedList


def test_discard_existing_value():
    """Test discard removes an existing value from the list."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(3)
    assert list(sl) == [1, 2, 4, 5]


def test_discard_nonexistent_value():
    """Test discard does nothing when value is not a member."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(10)
    assert list(sl) == [1, 2, 3, 4, 5]


def test_discard_from_empty_list():
    """Test discard on an empty list does nothing."""
    sl = SortedList()
    sl.discard(5)
    assert list(sl) == []


def test_discard_single_element():
    """Test discard removes the only element from a single-element list."""
    sl = SortedList([42])
    sl.discard(42)
    assert list(sl) == []


def test_discard_duplicate_values():
    """Test discard removes only one instance of a duplicate value."""
    sl = SortedList([1, 2, 2, 2, 3])
    sl.discard(2)
    assert list(sl) == [1, 2, 2, 3]


def test_discard_first_element():
    """Test discard removes the first element."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(1)
    assert list(sl) == [2, 3, 4, 5]


def test_discard_last_element():
    """Test discard removes the last element."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(5)
    assert list(sl) == [1, 2, 3, 4]


def test_discard_middle_element():
    """Test discard removes an element in the middle."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(3)
    assert list(sl) == [1, 2, 4, 5]


def test_discard_multiple_times():
    """Test discard is idempotent - calling multiple times on same value."""
    sl = SortedList([1, 2, 3])
    sl.discard(2)
    sl.discard(2)
    sl.discard(2)
    assert list(sl) == [1, 3]


def test_discard_with_negative_values():
    """Test discard works with negative values."""
    sl = SortedList([-5, -2, 0, 3, 7])
    sl.discard(-2)
    assert list(sl) == [-5, 0, 3, 7]


def test_discard_with_zero():
    """Test discard works with zero."""
    sl = SortedList([-1, 0, 1])
    sl.discard(0)
    assert list(sl) == [-1, 1]