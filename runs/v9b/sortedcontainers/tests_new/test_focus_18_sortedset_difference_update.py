from sortedcontainers import SortedSet


def test_difference_update_empty_set():
    """Test difference_update on an empty set."""
    ss = SortedSet()
    result = ss.difference_update([1, 2, 3])
    assert result is ss
    assert len(ss) == 0
    assert list(ss) == []


def test_difference_update_empty_iterables():
    """Test difference_update with empty iterables."""
    ss = SortedSet([1, 2, 3, 4, 5])
    result = ss.difference_update()
    assert result is ss
    assert len(ss) == 5
    assert list(ss) == [1, 2, 3, 4, 5]


def test_difference_update_small_set_many_values():
    """Test when values to remove is small compared to set size."""
    # Set has 10 elements, removing 2 values
    # 4 * 2 = 8, 8 > 10 is False, so use discard path
    ss = SortedSet(range(10))
    result = ss.difference_update([5, 6])
    assert result is ss
    assert len(ss) == 8
    assert list(ss) == [0, 1, 2, 3, 4, 7, 8, 9]


def test_difference_update_large_set_few_values():
    """Test when values to remove is large compared to set size."""
    # Set has 3 elements, removing 2 values
    # 4 * 2 = 8, 8 > 3 is True, so use rebuild path
    ss = SortedSet([1, 2, 3])
    result = ss.difference_update([1, 2])
    assert result is ss
    assert len(ss) == 1
    assert list(ss) == [3]


def test_difference_update_boundary_exact():
    """Test at the exact boundary where 4 * len(values) == len(_set)."""
    # Set has 8 elements, removing 2 values
    # 4 * 2 = 8, 8 > 8 is False, so use discard path
    ss = SortedSet(range(8))
    result = ss.difference_update([5, 6])
    assert result is ss
    assert len(ss) == 6
    assert list(ss) == [0, 1, 2, 3, 4, 7]


def test_difference_update_just_over_boundary():
    """Test just over the boundary where 4 * len(values) > len(_set)."""
    # Set has 8 elements, removing 3 values
    # 4 * 3 = 12, 12 > 8 is True, so use rebuild path
    ss = SortedSet(range(8))
    result = ss.difference_update([5, 6, 7])
    assert result is ss
    assert len(ss) == 5
    assert list(ss) == [0, 1, 2, 3, 4]


def test_difference_update_multiple_iterables():
    """Test difference_update with multiple iterable arguments."""
    ss = SortedSet(range(10))
    result = ss.difference_update([1, 2], [3, 4], [5, 6])
    assert result is ss
    assert len(ss) == 4
    assert list(ss) == [0, 7, 8, 9]


def test_difference_update_with_duplicates():
    """Test difference_update with duplicate values in iterables."""
    # Duplicates are handled by the set(*iterables) call
    ss = SortedSet(range(10))
    result = ss.difference_update([1, 1, 2, 2, 3])
    assert result is ss
    assert len(ss) == 7
    assert list(ss) == [0, 4, 5, 6, 7, 8, 9]


def test_difference_update_returns_self():
    """Test that difference_update returns the set itself."""
    ss = SortedSet([1, 2, 3])
    result = ss.difference_update([1])
    assert result is ss
    assert list(ss) == [2, 3]


def test_difference_update_no_overlap():
    """Test difference_update when iterables have no overlap with set."""
    ss = SortedSet([1, 2, 3])
    result = ss.difference_update([4, 5, 6])
    assert result is ss
    assert len(ss) == 3
    assert list(ss) == [1, 2, 3]