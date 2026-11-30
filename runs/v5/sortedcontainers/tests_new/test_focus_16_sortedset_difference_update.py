from sortedcontainers import SortedSet


def test_difference_update_basic():
    """Basic difference_update removes elements and maintains order."""
    ss = SortedSet([1, 2, 3, 4, 5])
    ss.difference_update([2, 4])
    assert ss == SortedSet([1, 3, 5])


def test_difference_update_empty_set():
    """difference_update on empty set returns empty set."""
    ss = SortedSet()
    ss.difference_update([1, 2, 3])
    assert ss == SortedSet()


def test_difference_update_remove_all():
    """Removing all elements results in empty set."""
    ss = SortedSet([1, 2, 3])
    ss.difference_update([1, 2, 3])
    assert ss == SortedSet()


def test_difference_update_nonexistent_elements():
    """Removing non-existent elements has no effect."""
    ss = SortedSet([1, 2, 3])
    ss.difference_update([4, 5, 6])
    assert ss == SortedSet([1, 2, 3])


def test_difference_update_threshold_boundary():
    """Test when 4 * len(values) == len(_set) exactly (boundary case)."""
    # With 4 elements in set and 1 value to remove: 4 * 1 = 4, not > 4, so else branch
    ss = SortedSet([1, 2, 3, 4])
    ss.difference_update([2])
    assert ss == SortedSet([1, 3, 4])


def test_difference_update_threshold_above():
    """Test when 4 * len(values) > len(_set), rebuild path taken."""
    # With 5 elements in set and 2 values to remove: 4 * 2 = 8 > 5, so if branch
    ss = SortedSet([1, 2, 3, 4, 5])
    ss.difference_update([1, 5])
    assert ss == SortedSet([2, 3, 4])


def test_difference_update_threshold_below():
    """Test when 4 * len(values) < len(_set), discard path taken."""
    # With 10 elements in set and 1 value to remove: 4 * 1 = 4 < 10, so else branch
    ss = SortedSet(range(10))
    ss.difference_update([5])
    assert ss == SortedSet([0, 1, 2, 3, 4, 6, 7, 8, 9])


def test_difference_update_multiple_iterables():
    """Test difference_update with multiple iterables argument."""
    ss = SortedSet([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    ss.difference_update([1, 2], [8, 9], [10])
    assert ss == SortedSet([3, 4, 5, 6, 7])


def test_difference_update_sorted_order_preserved():
    """Verify sorted order is maintained after difference_update."""
    ss = SortedSet([5, 3, 1, 4, 2])  # unsorted input
    ss.difference_update([2, 4])
    assert list(ss) == [1, 3, 5]


def test_difference_update_returns_self():
    """difference_update returns self."""
    ss = SortedSet([1, 2, 3])
    result = ss.difference_update([1])
    assert result is ss


def test_difference_update_with_empty_iterable():
    """difference_update with empty iterable does nothing."""
    ss = SortedSet([1, 2, 3])
    ss.difference_update([])
    assert ss == SortedSet([1, 2, 3])


def test_difference_update_single_element_set():
    """Test with single element set."""
    ss = SortedSet([1])
    ss.difference_update([1])
    assert ss == SortedSet()


def test_difference_update_preserves_duplicates_in_input():
    """duplicate values in iterables should only be removed once."""
    ss = SortedSet([1, 2, 3])
    ss.difference_update([1, 1, 1])
    assert ss == SortedSet([2, 3])