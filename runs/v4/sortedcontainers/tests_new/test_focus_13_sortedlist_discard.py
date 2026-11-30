from sortedcontainers import SortedList


def test_discard_existing_value():
    """Discard removes an existing value from the sorted list."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(3)
    assert sl == [1, 2, 4, 5]


def test_discard_nonexistent_value():
    """Discard does nothing if value is not in the list."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(10)
    assert sl == [1, 2, 3, 4, 5]


def test_discard_empty_list():
    """Discard on empty list does nothing."""
    sl = SortedList()
    sl.discard(5)
    assert sl == []


def test_discard_first_element():
    """Discard removes the first element."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(1)
    assert sl == [2, 3, 4, 5]


def test_discard_last_element():
    """Discard removes the last element."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(5)
    assert sl == [1, 2, 3, 4]


def test_discard_duplicate_value():
    """Discard removes only one instance of a duplicate value."""
    sl = SortedList([1, 2, 2, 2, 3])
    sl.discard(2)
    assert sl == [1, 2, 2, 3]


def test_discard_value_equal_to_boundary():
    """Discard value at exact boundary of the list."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(3)
    assert sl == [1, 2, 4, 5]


def test_discard_multiple_times():
    """Discard can be called multiple times safely."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(3)
    sl.discard(3)  # Should be ignored after removal
    sl.discard(1)
    assert sl == [2, 4, 5]


def test_discard_with_negative_values():
    """Discard works with negative values."""
    sl = SortedList([-5, -2, 0, 3, 7])
    sl.discard(-2)
    assert sl == [-5, 0, 3, 7]


def test_discard_with_float_values():
    """Discard works with float values."""
    sl = SortedList([1.5, 2.5, 3.5, 4.5])
    sl.discard(3.5)
    assert sl == [1.5, 2.5, 4.5]