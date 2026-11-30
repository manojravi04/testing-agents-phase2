from sortedcontainers import SortedList

def test_discard_nonexistent_value():
    """Test discarding a value that doesn't exist - should do nothing."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(0)
    assert sl == [1, 2, 3, 4, 5]
    sl.discard(10)
    assert sl == [1, 2, 3, 4, 5]

def test_discard_empty_list():
    """Test discarding from an empty sorted list."""
    sl = SortedList()
    sl.discard(1)
    assert sl == []

def test_discard_with_key_function():
    """Test discarding with a key function."""

    def key(x):
        return x % 3
    sl = SortedList([1, 2, 4, 5, 7], key=key)
    sl.discard(4)
    assert sl == SortedList([1, 2, 5, 7], key=key)
