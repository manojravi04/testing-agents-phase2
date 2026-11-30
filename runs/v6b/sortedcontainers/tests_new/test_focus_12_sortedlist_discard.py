from sortedcontainers import SortedList

def test_discard_nonexistent_value():
    """Test discarding a value that doesn't exist - should do nothing."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(10)
    assert sl == [1, 2, 3, 4, 5]

def test_discard_from_empty_list():
    """Test discarding from an empty list."""
    sl = SortedList()
    sl.discard(1)
    assert sl == []

def test_discard_value_between_elements():
    """Test discarding a value that's not in the list but is between existing values."""
    sl = SortedList([1, 3, 5, 7, 9])
    sl.discard(4)
    assert sl == [1, 3, 5, 7, 9]
