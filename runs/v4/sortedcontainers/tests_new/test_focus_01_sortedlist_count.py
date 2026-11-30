import pytest
from sortedcontainers import SortedList


def test_count_empty_list():
    """Test count returns 0 for empty list.

    This tests the code path where _maxes is empty.
    """
    sl = SortedList()
    assert sl.count(1) == 0


def test_count_value_not_in_list():
    """Test count returns 0 for value not present in list.

    This tests the code path where pos_left != len(_maxes),
    indicating the value is beyond all maxes.
    """
    sl = SortedList([1, 2, 3])
    assert sl.count(5) == 0
    assert sl.count(0) == 0


def test_count_single_value():
    """Test count on list with single value."""
    sl = SortedList([1])
    assert sl.count(1) == 1
    assert sl.count(2) == 0


def test_count_multiple_duplicates():
    """Test count with multiple duplicate values.

    Example from docstring: [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
    count(3) should return 3.
    """
    sl = SortedList([1, 2, 2, 3, 3, 3, 4, 4, 4, 4])
    assert sl.count(3) == 3
    assert sl.count(4) == 4
    assert sl.count(2) == 2
    assert sl.count(1) == 1


def test_count_value_at_beginning():
    """Test count for value at beginning of list.

    This tests the code path where pos_right == len(_maxes),
    indicating the value is at or past the last group.
    """
    sl = SortedList([1, 1, 1, 2, 3])
    assert sl.count(1) == 3
    assert sl.count(2) == 1
    assert sl.count(3) == 1


def test_count_value_at_end():
    """Test count for value at end of list.

    This tests the code path where pos_right == len(_maxes),
    indicating the value is at or past the last group.
    """
    sl = SortedList([1, 2, 3, 3, 3])
    assert sl.count(3) == 3
    assert sl.count(2) == 1


def test_count_with_key_function():
    """Test count with key function.

    When key is used, values are compared using the key.
    """
    sl = SortedList([1, 2, 2, 3, 3, 3, 4, 4, 4, 4], key=lambda x: x * 2)
    assert sl.count(6) == 3  # 3 * 2 = 6
    assert sl.count(8) == 4  # 4 * 2 = 8
    assert sl.count(4) == 0  # 2 * 2 = 4, but 2 is not in original list


def test_count_after_add():
    """Test count after adding values dynamically.

    This tests the code path after multiple operations.
    """
    sl = SortedList([1, 2, 3])
    sl.add(2)
    sl.add(2)
    assert sl.count(2) == 2
    assert sl.count(3) == 1
    assert sl.count(4) == 0


def test_count_after_update():
    """Test count after update with multiple values.

    This tests the code path after bulk operations.
    """
    sl = SortedList([1, 2, 3])
    sl.update([2, 2, 3, 3, 3])
    assert sl.count(2) == 3
    assert sl.count(3) == 4
    assert sl.count(1) == 1


def test_count_with_negative_values():
    """Test count with negative values."""
    sl = SortedList([-3, -2, -2, -1, 0, 0, 0, 1])
    assert sl.count(-2) == 2
    assert sl.count(0) == 3
    assert sl.count(-3) == 1


def test_count_with_float_values():
    """Test count with float values."""
    sl = SortedList([1.0, 2.0, 2.0, 3.0, 3.0, 3.0, 4.0])
    assert sl.count(3.0) == 3
    assert sl.count(2.0) == 2
    assert sl.count(1.5) == 0