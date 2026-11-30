from sortedcontainers import SortedList


def test_update_basic_unsorted():
    """Test basic update with unsorted input."""
    sl = SortedList()
    sl.update([3, 1, 2])
    assert sl == [1, 2, 3]


def test_update_empty_iterable():
    """Test update with empty iterable does nothing."""
    sl = SortedList([1, 2, 3])
    sl.update([])
    assert sl == [1, 2, 3]


def test_update_on_empty_sortedList():
    """Test update on initially empty SortedList."""
    sl = SortedList()
    sl.update([5, 3, 1, 2, 4])
    assert sl == [1, 2, 3, 4, 5]


def test_update_many_items_triggers_rebuild():
    """Test update with many items that triggers rebuild (len * 4 >= len)."""
    # Start with 10 items
    sl = SortedList(range(10))
    # Adding 10 more items: 10 * 4 = 40 >= 10, should trigger rebuild
    sl.update(range(10, 20))
    assert sl == list(range(20))


def test_update_few_items_no_rebuild():
    """Test update with few items that doesn't trigger rebuild."""
    # Start with 100 items
    sl = SortedList(range(100))
    # Adding 10 items: 10 * 4 = 40 < 100, should NOT trigger rebuild
    sl.update(range(100, 110))
    assert sl == list(range(110))


def test_update_with_duplicates():
    """Test update preserves duplicates and maintains order."""
    sl = SortedList([1, 2, 3])
    sl.update([2, 2, 4, 4, 4])
    # Original: [1, 2, 3], adding [2, 2, 4, 4, 4]
    # Expected: [1, 2, 2, 2, 3, 4, 4, 4]
    assert sl == [1, 2, 2, 2, 3, 4, 4, 4]


def test_update_maintains_sorted_order():
    """Test that update maintains sorted order."""
    sl = SortedList([50, 30, 20, 10])
    sl.update([60, 40, 25, 35])
    assert sl == [10, 20, 25, 30, 35, 40, 50, 60]


def test_update_multiple_times():
    """Test multiple sequential updates."""
    sl = SortedList()
    sl.update([1, 3, 5])
    sl.update([2, 4, 6])
    sl.update([7, 8, 9])
    assert sl == [1, 2, 3, 4, 5, 6, 7, 8, 9]


def test_update_with_negative_numbers():
    """Test update with negative numbers."""
    sl = SortedList()
    sl.update([-5, -1, -3, 0, 1])
    assert sl == [-5, -3, -1, 0, 1]


def test_update_large_values():
    """Test update with large numeric values."""
    sl = SortedList()
    sl.update([1000000, 1, 500000, 250000, 750000])
    assert sl == [1, 250000, 500000, 750000, 1000000]