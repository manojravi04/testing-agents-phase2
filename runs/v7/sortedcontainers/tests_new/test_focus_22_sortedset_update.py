from sortedcontainers import SortedSet


def test_update_with_list():
    """Update with a single list should add all values."""
    ss = SortedSet([1, 2, 3])
    result = ss.update([4, 5, 6])
    assert result is ss
    assert list(ss) == [1, 2, 3, 4, 5, 6]


def test_update_with_multiple_iterables():
    """Update with multiple iterables should combine all values."""
    ss = SortedSet([1, 2, 3])
    result = ss.update([4, 5], (6, 7), {8, 9})
    assert result is ss
    assert list(ss) == [1, 2, 3, 4, 5, 6, 7, 8, 9]


def test_update_empty_iterables():
    """Update with no arguments should return self unchanged."""
    ss = SortedSet([1, 2, 3])
    result = ss.update()
    assert result is ss
    assert list(ss) == [1, 2, 3]


def test_update_with_empty_list():
    """Update with an empty list should return self unchanged."""
    ss = SortedSet([1, 2, 3])
    result = ss.update([])
    assert result is ss
    assert list(ss) == [1, 2, 3]


def test_update_rebuild_threshold_exceeded():
    """Test rebuild when 4 * len(values) > len(_set)."""
    # Start with 3 items: len(_set) = 3
    # Add 4 new values: len(values) = 4
    # 4 * 4 = 16 > 3, so rebuild should occur
    ss = SortedSet([1, 2, 3])
    result = ss.update([4, 5, 6, 7])
    assert result is ss
    assert list(ss) == [1, 2, 3, 4, 5, 6, 7]


def test_update_rebuild_threshold_not_exceeded():
    """Test no rebuild when 4 * len(values) <= len(_set)."""
    # Start with 4 items: len(_set) = 4
    # Add 2 new values: len(values) = 2
    # 4 * 2 = 8, which is NOT > 4, so no rebuild
    ss = SortedSet([1, 2, 3, 4])
    result = ss.update([5, 6])
    assert result is ss
    assert list(ss) == [1, 2, 3, 4, 5, 6]


def test_update_rebuild_at_exact_boundary():
    """Test at exact boundary: 4 * len(values) == len(_set)."""
    # Start with 8 items: len(_set) = 8
    # Add 2 new values: len(values) = 2
    # 4 * 2 = 8, which is NOT > 8 (equal), so no rebuild
    ss = SortedSet(range(8))
    result = ss.update([8, 9])
    assert result is ss
    assert list(ss) == [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]


def test_update_rebuild_just_past_boundary():
    """Test just past boundary: 4 * len(values) == len(_set) + 1."""
    # Start with 8 items: len(_set) = 8
    # Add 3 new values: len(values) = 3
    # 4 * 3 = 12, which IS > 8, so rebuild should occur
    ss = SortedSet(range(8))
    result = ss.update([8, 9, 10])
    assert result is ss
    assert list(ss) == [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


def test_update_with_duplicates():
    """Update with duplicates should not add them again."""
    ss = SortedSet([1, 2, 3])
    result = ss.update([1, 2, 3, 4, 5])
    assert result is ss
    assert list(ss) == [1, 2, 3, 4, 5]


def test_update_on_empty_set():
    """Update on empty set should work correctly."""
    ss = SortedSet()
    result = ss.update([1, 2, 3])
    assert result is ss
    assert list(ss) == [1, 2, 3]


def test_update_with_single_value_in_list():
    """Update with a single value in a list."""
    ss = SortedSet([1, 2, 3])
    result = ss.update([4])
    assert result is ss
    assert list(ss) == [1, 2, 3, 4]


def test_update_preserves_order():
    """Update should maintain sorted order."""
    ss = SortedSet([5, 3, 1])
    result = ss.update([4, 2, 6])
    assert result is ss
    assert list(ss) == [1, 2, 3, 4, 5, 6]