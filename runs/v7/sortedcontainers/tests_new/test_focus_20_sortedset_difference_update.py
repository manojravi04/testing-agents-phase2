from sortedcontainers import SortedSet


def test_difference_update_empty_set():
    """Test difference_update on an empty set."""
    ss = SortedSet()
    result = ss.difference_update([1, 2, 3])
    assert result is ss
    assert len(ss) == 0
    assert list(ss) == []


def test_difference_update_empty_iterable():
    """Test difference_update with empty iterable."""
    ss = SortedSet([1, 2, 3, 4, 5])
    result = ss.difference_update([])
    assert result is ss
    assert list(ss) == [1, 2, 3, 4, 5]


def test_difference_update_exact_threshold_boundary():
    """Test at the exact threshold where 4 * len(values) == len(_set)."""
    # Create a set with size 4, and try to remove 1 value
    # 4 * 1 = 4, so 4 > 4 is False, should use discard path
    ss = SortedSet([1, 2, 3, 4])
    result = ss.difference_update([1])
    assert result is ss
    assert list(ss) == [2, 3, 4]


def test_difference_update_just_above_threshold():
    """Test just above the threshold where 4 * len(values) > len(_set)."""
    # Create a set with size 3, and try to remove 1 value
    # 4 * 1 = 4, so 4 > 3 is True, should use rebuild path
    ss = SortedSet([1, 2, 3])
    result = ss.difference_update([1])
    assert result is ss
    assert list(ss) == [2, 3]


def test_difference_update_just_below_threshold():
    """Test just below the threshold where 4 * len(values) <= len(_set)."""
    # Create a set with size 4, and try to remove 1 value
    # 4 * 1 = 4, so 4 > 4 is False, should use discard path
    ss = SortedSet([1, 2, 3, 4])
    result = ss.difference_update([1, 2])
    assert result is ss
    assert list(ss) == [3, 4]


def test_difference_update_multiple_iterables():
    """Test difference_update with multiple iterables."""
    ss = SortedSet([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    result = ss.difference_update([1, 2], [8, 9], [3, 4])
    assert result is ss
    assert list(ss) == [5, 6, 7, 10]


def test_difference_update_all_values_removed():
    """Test removing all values from the set."""
    ss = SortedSet([1, 2, 3])
    result = ss.difference_update([1, 2, 3])
    assert result is ss
    assert len(ss) == 0
    assert list(ss) == []


def test_difference_update_values_not_in_set():
    """Test difference_update with values not in the set."""
    ss = SortedSet([1, 2, 3])
    result = ss.difference_update([4, 5, 6])
    assert result is ss
    assert list(ss) == [1, 2, 3]


def test_difference_update_single_element_set():
    """Test difference_update on a single element set."""
    ss = SortedSet([1])
    result = ss.difference_update([1])
    assert result is ss
    assert len(ss) == 0
    assert list(ss) == []


def test_difference_update_preserves_order():
    """Test that difference_update maintains sorted order."""
    ss = SortedSet([1, 3, 5, 7, 9])
    result = ss.difference_update([3, 7])
    assert result is ss
    assert list(ss) == [1, 5, 9]


def test_difference_update_with_duplicates_in_iterable():
    """Test difference_update with duplicate values in the iterable."""
    ss = SortedSet([1, 2, 3, 4, 5])
    result = ss.difference_update([2, 2, 2, 4])
    assert result is ss
    assert list(ss) == [1, 3, 5]


def test_difference_update_large_set_small_removal():
    """Test difference_update on large set with small removal (below threshold)."""
    ss = SortedSet(range(100))
    result = ss.difference_update([50])
    assert result is ss
    assert len(ss) == 99
    assert 50 not in ss
    assert list(ss)[:5] == [0, 1, 2, 3, 4]


def test_difference_update_large_set_large_removal():
    """Test difference_update on large set with large removal (above threshold)."""
    ss = SortedSet(range(10))
    result = ss.difference_update([0, 1, 2, 3, 4, 5, 6, 7])
    assert result is ss
    assert len(ss) == 2
    assert list(ss) == [8, 9]