from sortedcontainers import SortedSet


def test_difference_update_basic():
    """Test basic difference_update functionality with single iterable."""
    ss = SortedSet([1, 2, 3, 4, 5])
    ss.difference_update([3, 4])
    assert list(ss) == [1, 2, 5]


def test_difference_update_multiple_iterables():
    """Test difference_update with multiple iterables."""
    ss = SortedSet([1, 2, 3, 4, 5, 6, 7, 8])
    ss.difference_update([2, 3], [6, 7])
    assert list(ss) == [1, 4, 5, 8]


def test_difference_update_empty_set():
    """Test difference_update on empty set."""
    ss = SortedSet()
    ss.difference_update([1, 2, 3])
    assert list(ss) == []


def test_difference_update_empty_iterable():
    """Test difference_update with empty iterable."""
    ss = SortedSet([1, 2, 3])
    ss.difference_update([])
    assert list(ss) == [1, 2, 3]


def test_difference_update_no_overlap():
    """Test difference_update when iterables have no overlap."""
    ss = SortedSet([1, 2, 3])
    ss.difference_update([4, 5, 6])
    assert list(ss) == [1, 2, 3]


def test_difference_update_single_element():
    """Test difference_update removing single element."""
    ss = SortedSet([1, 2, 3])
    ss.difference_update([2])
    assert list(ss) == [1, 3]


def test_difference_update_repeated_values():
    """Test difference_update with repeated values in iterables."""
    ss = SortedSet([1, 2, 3, 4, 5])
    ss.difference_update([2, 2, 2, 4])
    assert list(ss) == [1, 3, 5]


def test_difference_update_large_set():
    """Test difference_update on a larger set to exercise optimization path."""
    ss = SortedSet(range(100))
    ss.difference_update(range(10, 20))
    assert list(ss) == list(range(100))[:10] + list(range(100))[20:]