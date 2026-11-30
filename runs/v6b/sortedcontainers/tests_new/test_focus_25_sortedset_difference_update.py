from sortedcontainers import SortedSet

def test_difference_update_empty_iterable():
    """Test removing nothing from the set."""
    ss = SortedSet([1, 2, 3, 4, 5])
    result = ss.difference_update([])
    assert ss == SortedSet([1, 2, 3, 4, 5])

def test_difference_update_remove_all():
    """Test removing all elements from the set."""
    ss = SortedSet([1, 2, 3, 4, 5])
    result = ss.difference_update([1, 2, 3, 4, 5])
    assert ss == SortedSet()

def test_difference_update_remove_nonexistent():
    """Test removing values not in the set."""
    ss = SortedSet([1, 2, 3, 4, 5])
    result = ss.difference_update([6, 7, 8])
    assert ss == SortedSet([1, 2, 3, 4, 5])

def test_difference_update_with_duplicates_in_iterable():
    """Test removing duplicates from the iterable."""
    ss = SortedSet([1, 2, 3, 4, 5])
    result = ss.difference_update([1, 1, 1, 2, 2, 2])
    assert ss == SortedSet([3, 4, 5])

def test_difference_update_empty_set():
    """Test difference_update on an empty set."""
    ss = SortedSet()
    result = ss.difference_update([1, 2, 3])
    assert ss == SortedSet()

def test_difference_update_single_element():
    """Test difference_update on a single element set."""
    ss = SortedSet([1])
    result = ss.difference_update([1])
    assert ss == SortedSet()

def test_difference_update_return_self():
    """Test that difference_update returns the set itself."""
    ss = SortedSet([1, 2, 3, 4, 5])
    result = ss.difference_update([2, 3])
    assert result is ss
