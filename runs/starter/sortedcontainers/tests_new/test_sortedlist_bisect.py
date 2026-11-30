"""Test SortedList bisect methods for edge cases."""

from sortedcontainers import SortedList


def test_bisect_left_empty_list():
    """bisect_left on empty list should return 0, not 1."""
    sl = SortedList()
    result = sl.bisect_left(100)
    assert result == 0, f"Expected 0 for empty list, got {result}"


def test_bisect_right_empty_list():
    """bisect_right on empty list should return 0."""
    sl = SortedList()
    result = sl.bisect_right(100)
    assert result == 0, f"Expected 0 for empty list, got {result}"


def test_bisect_left_single_element():
    """bisect_left with single element should return correct index."""
    sl = SortedList([10])
    result = sl.bisect_left(10)
    assert result == 0, f"Expected 0 for value 10 in [10], got {result}"


def test_bisect_right_single_element():
    """bisect_right with single element should return correct index."""
    sl = SortedList([10])
    result = sl.bisect_right(10)
    assert result == 1, f"Expected 1 for value 10 in [10], got {result}"


def test_bisect_left_with_duplicates():
    """bisect_left should return first position of value."""
    sl = SortedList([1, 2, 2, 3])
    result = sl.bisect_left(2)
    assert result == 1, f"Expected 1 for value 2 in [1,2,2,3], got {result}"


def test_bisect_right_with_duplicates():
    """bisect_right should return position after last occurrence."""
    sl = SortedList([1, 2, 2, 3])
    result = sl.bisect_right(2)
    assert result == 3, f"Expected 3 for value 2 in [1,2,2,3], got {result}"


def test_bisect_left_value_not_in_list():
    """bisect_left for value not in list should return correct insertion point."""
    sl = SortedList([1, 3, 5])
    result = sl.bisect_left(4)
    assert result == 2, f"Expected 2 for value 4 in [1,3,5], got {result}"


def test_bisect_right_value_not_in_list():
    """bisect_right for value not in list should return correct insertion point."""
    sl = SortedList([1, 3, 5])
    result = sl.bisect_right(4)
    assert result == 2, f"Expected 2 for value 4 in [1,3,5], got {result}"


def test_bisect_left_boundary_values():
    """bisect_left should handle boundary values correctly."""
    sl = SortedList([1, 2, 3, 4, 5])
    assert sl.bisect_left(0) == 0
    assert sl.bisect_left(1) == 0
    assert sl.bisect_left(2) == 1
    assert sl.bisect_left(5) == 4
    assert sl.bisect_left(6) == 5


def test_bisect_right_boundary_values():
    """bisect_right should handle boundary values correctly."""
    sl = SortedList([1, 2, 3, 4, 5])
    assert sl.bisect_right(0) == 0
    assert sl.bisect_right(1) == 1
    assert sl.bisect_right(2) == 2
    assert sl.bisect_right(5) == 5
    assert sl.bisect_right(6) == 5
