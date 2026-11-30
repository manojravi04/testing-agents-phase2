from sortedcontainers import SortedList


def test_update_empty_list():
    """Test update on empty sorted list."""
    sl = SortedList()
    sl.update([3, 1, 2])
    assert sl == [1, 2, 3]


def test_update_small_list():
    """Test update on small sorted list."""
    sl = SortedList([1, 2, 3])
    sl.update([4, 5, 6])
    assert sl == [1, 2, 3, 4, 5, 6]


def test_update_at_threshold_boundary():
    """Test update when len(values) * 4 equals len(sorted list)."""
    # When len(values) * 4 == len(sl), the condition should trigger rebuild
    sl = SortedList([1, 2, 3, 4])  # len = 4
    # Adding 4 values: len(values) * 4 = 16, which is >= 4
    sl.update([5, 6, 7, 8])
    assert sl == [1, 2, 3, 4, 5, 6, 7, 8]


def test_update_below_threshold():
    """Test update when len(values) * 4 is less than len(sorted list)."""
    # When len(values) * 4 < len(sl), the condition should NOT trigger rebuild
    sl = SortedList([1, 2, 3, 4, 5, 6, 7, 8])  # len = 8
    # Adding 1 value: len(values) * 4 = 4, which is < 8
    sl.update([9])
    assert sl == [1, 2, 3, 4, 5, 6, 7, 8, 9]


def test_update_above_threshold():
    """Test update when len(values) * 4 is greater than len(sorted list)."""
    # When len(values) * 4 > len(sl), the condition should trigger rebuild
    sl = SortedList([1, 2, 3])  # len = 3
    # Adding 2 values: len(values) * 4 = 8, which is > 3
    sl.update([4, 5])
    assert sl == [1, 2, 3, 4, 5]


def test_update_with_duplicates():
    """Test update preserves duplicates in sorted order."""
    sl = SortedList()
    sl.update([3, 1, 2, 1, 2, 3])
    assert sl == [1, 1, 2, 2, 3, 3]


def test_update_with_negative_values():
    """Test update with negative values maintains sorted order."""
    sl = SortedList([1, 2, 3])
    sl.update([-1, -2, -3])
    assert sl == [-3, -2, -1, 1, 2, 3]


def test_update_mixed_positive_negative():
    """Test update with mixed positive and negative values."""
    sl = SortedList([1, 2, 3])
    sl.update([-5, 0, 10])
    assert sl == [-5, 0, 1, 2, 3, 10]


def test_update_single_value():
    """Test update with a single value."""
    sl = SortedList([1, 2, 3])
    sl.update([5])
    assert sl == [1, 2, 3, 5]


def test_update_many_values():
    """Test update with many values triggers rebuild."""
    sl = SortedList([1, 2, 3])  # len = 3
    # Adding 10 values: len(values) * 4 = 40, which is > 3
    sl.update(range(10, 20))
    assert sl == [1, 2, 3, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]


def test_update_with_empty_iterable():
    """Test update with empty iterable."""
    sl = SortedList([1, 2, 3])
    sl.update([])
    assert sl == [1, 2, 3]


def test_update_repeated_updates():
    """Test multiple updates maintain sorted order."""
    sl = SortedList()
    sl.update([3, 1])
    sl.update([2, 4])
    sl.update([0, 5])
    assert sl == [0, 1, 2, 3, 4, 5]