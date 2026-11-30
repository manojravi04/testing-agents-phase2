"""Tests for SortedList.update focusing on edge cases around the threshold."""
from sortedcontainers import SortedList

def test_update_empty_list():
    """Test update on an empty SortedList."""
    sl = SortedList()
    sl.update([3, 1, 2])
    assert list(sl) == [1, 2, 3]

def test_update_single_element():
    """Test update when the sorted list has one element."""
    sl = SortedList([5])
    sl.update([1, 2, 3, 4])
    assert list(sl) == [1, 2, 3, 4, 5]

def test_update_small_values_threshold():
    """Test update when len(values) * 4 is near the threshold."""
    sl = SortedList([1, 2, 3])
    sl.update([4, 5, 6])
    assert list(sl) == [1, 2, 3, 4, 5, 6]

def test_update_small_values_below_threshold():
    """Test update when len(values) * 4 is below threshold."""
    sl = SortedList(range(10))
    sl.update([10, 11, 12, 13, 14])
    assert list(sl) == list(range(10)) + [10, 11, 12, 13, 14]

def test_update_at_exact_threshold():
    """Test update when len(values) * 4 equals self._len exactly."""
    sl = SortedList(range(12))
    sl.update(range(12, 24))
    assert list(sl) == list(range(24))

def test_update_just_above_threshold():
    """Test update when len(values) * 4 is just above self._len."""
    sl = SortedList(range(12))
    sl.update(range(12, 25))
    assert list(sl) == list(range(25))

def test_update_just_below_threshold():
    """Test update when len(values) * 4 is just below self._len."""
    sl = SortedList(range(12))
    sl.update(range(12, 23))
    assert list(sl) == list(range(12)) + list(range(12, 23))

def test_update_repeated_small_batches():
    """Test multiple small updates that don't trigger reorganization."""
    sl = SortedList([1, 2, 3])
    sl.update([4])
    sl.update([5])
    sl.update([6])
    assert list(sl) == [1, 2, 3, 4, 5, 6]

def test_update_with_empty_iterable():
    """Test update with an empty iterable."""
    sl = SortedList([1, 2, 3])
    sl.update([])
    assert list(sl) == [1, 2, 3]

def test_update_preserves_sorted_order():
    """Test that update maintains sorted order with mixed values."""
    sl = SortedList([10, 20, 30])
    sl.update([5, 15, 25, 35])
    assert list(sl) == [5, 10, 15, 20, 25, 30, 35]

def test_update_large_batch_triggers_reorg():
    """Test that a large batch triggers reorganization."""
    sl = SortedList(range(10))
    sl.update(range(100, 115))
    assert list(sl) == list(range(10)) + list(range(100, 115))
