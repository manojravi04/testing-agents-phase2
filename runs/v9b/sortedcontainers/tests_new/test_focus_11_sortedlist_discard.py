from sortedcontainers import SortedList


def test_discard_existing_value():
    """Test that discarding an existing value removes it from the sorted list."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(3)
    assert sl == [1, 2, 4, 5]


def test_discard_nonexistent_value():
    """Test that discarding a value not in the list does nothing."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(10)
    assert sl == [1, 2, 3, 4, 5]


def test_discard_empty_list():
    """Test that discard on an empty list does nothing."""
    sl = SortedList()
    sl.discard(1)
    assert sl == []


def test_discard_single_element():
    """Test that discarding the only element empties the list."""
    sl = SortedList([1])
    sl.discard(1)
    assert sl == []


def test_discard_first_element():
    """Test that discarding the first element works correctly."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(1)
    assert sl == [2, 3, 4, 5]


def test_discard_last_element():
    """Test that discarding the last element works correctly."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(5)
    assert sl == [1, 2, 3, 4]


def test_discard_duplicate_values():
    """Test that discarding one occurrence of a duplicate value removes only one."""
    sl = SortedList([1, 1, 1, 2, 3])
    sl.discard(1)
    assert sl == [1, 1, 2, 3]


def test_discard_multiple_nonexistent():
    """Test that discarding a non-existent value multiple times does nothing."""
    sl = SortedList([1, 2, 3])
    sl.discard(10)
    sl.discard(10)
    sl.discard(10)
    assert sl == [1, 2, 3]