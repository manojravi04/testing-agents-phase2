from sortedcontainers import SortedSet

def test_update_triggers_rebuild_condition():
    """Test update when 4 * len(values) > len(_set) is True."""
    ss = SortedSet([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    ss.update([11, 12, 13])
    assert list(ss) == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
    assert len(ss) == 13

def test_update_no_rebuild_condition():
    """Test update when 4 * len(values) > len(_set) is False."""
    ss = SortedSet(range(100))
    ss.update([101, 102, 103, 104, 105])
    assert list(ss) == list(range(100)) + [101, 102, 103, 104, 105]
    assert len(ss) == 105

def test_update_empty_set():
    """Test update on empty set."""
    ss = SortedSet()
    ss.update([1, 2, 3])
    assert list(ss) == [1, 2, 3]
    assert len(ss) == 3

def test_update_duplicate_values():
    """Test update preserves uniqueness (set behavior)."""
    ss = SortedSet([1, 2, 3])
    ss.update([2, 3, 4])
    assert list(ss) == [1, 2, 3, 4]
    assert len(ss) == 4

def test_update_multiple_iterables():
    """Test update with multiple iterables."""
    ss = SortedSet([1, 2])
    ss.update([3, 4], [5, 6])
    assert list(ss) == [1, 2, 3, 4, 5, 6]
    assert len(ss) == 6

def test_update_empty_iterable():
    """Test update with empty iterable doesn't change set."""
    ss = SortedSet([1, 2, 3])
    ss.update([])
    assert list(ss) == [1, 2, 3]
    assert len(ss) == 3

def test_update_return_value():
    """Test that update returns self."""
    ss = SortedSet([1, 2, 3])
    result = ss.update([4, 5, 6])
    assert result is ss
