from sortedcontainers import SortedSet


def test_update_basic():
    """Test basic update adds new values and maintains order."""
    ss = SortedSet([1, 2, 3])
    ss.update([4, 5, 6])
    assert list(ss) == [1, 2, 3, 4, 5, 6]


def test_update_with_duplicates():
    """Test update handles duplicate values correctly."""
    ss = SortedSet([1, 2, 3])
    ss.update([2, 3, 4])
    # Duplicates should not be added
    assert list(ss) == [1, 2, 3, 4]


def test_update_empty_iterable():
    """Test update with empty iterable does not change set."""
    ss = SortedSet([1, 2, 3])
    ss.update([])
    assert list(ss) == [1, 2, 3]


def test_update_multiple_iterables():
    """Test update with multiple iterables combines all values."""
    ss = SortedSet([1, 2])
    ss.update([3, 4], [5, 6])
    assert list(ss) == [1, 2, 3, 4, 5, 6]


def test_update_preserves_sort_order():
    """Test that update maintains sorted order."""
    ss = SortedSet([5, 3, 1])
    ss.update([10, 7, 2])
    # Values should be in sorted order
    assert list(ss) == [1, 2, 3, 5, 7, 10]


def test_update_rebuilds_when_threshold_exceeded():
    """Test that update rebuilds internal structures when threshold is exceeded.
    
    The condition `4 * len(values) > len(_set)` triggers rebuild.
    When this is true, values are added one by one via _add.
    When false, the internal structures are rebuilt.
    """
    # Create a small set and add many values to trigger rebuild
    ss = SortedSet([1])
    # Adding 2 values: 4 * 2 = 8 > 1, so rebuild path
    ss.update([2, 3])
    assert list(ss) == [1, 2, 3]


def test_update_single_value():
    """Test update with single value."""
    ss = SortedSet([1, 2, 3])
    ss.update([4])
    assert list(ss) == [1, 2, 3, 4]


def test_update_large_set_small_addition():
    """Test update on large set with small addition.
    
    When the set is large, 4 * len(values) is likely <= len(_set),
    so rebuild path is taken.
    """
    ss = SortedSet(range(100))
    ss.update([100, 101, 102])
    assert list(ss) == list(range(100)) + [100, 101, 102]