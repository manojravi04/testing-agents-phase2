from sortedcontainers import SortedList


def test_discard_existing_value():
    """Test discarding a value that exists in the sorted list."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(3)
    assert sl == [1, 2, 4, 5]


def test_discard_nonexistent_value():
    """Test discarding a value that does not exist - should do nothing."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(10)
    assert sl == [1, 2, 3, 4, 5]


def test_discard_empty_list():
    """Test discarding from an empty sorted list."""
    sl = SortedList()
    sl.discard(5)
    assert sl == []


def test_discard_duplicates():
    """Test discarding one of multiple duplicate values."""
    sl = SortedList([1, 2, 3, 3, 3, 4, 5])
    sl.discard(3)
    # Discard should remove one instance, leaving 2 remaining
    assert sl == [1, 2, 3, 3, 4, 5]


def test_discard_first_element():
    """Test discarding the first element."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(1)
    assert sl == [2, 3, 4, 5]


def test_discard_last_element():
    """Test discarding the last element."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(5)
    assert sl == [1, 2, 3, 4]


def test_discard_single_element():
    """Test discarding the only element."""
    sl = SortedList([42])
    sl.discard(42)
    assert sl == []


def test_discard_with_duplicates_all_same():
    """Test discarding when all values are the same."""
    sl = SortedList([7, 7, 7, 7])
    sl.discard(7)
    # Should remove one 7, leaving three
    assert sl == [7, 7, 7]