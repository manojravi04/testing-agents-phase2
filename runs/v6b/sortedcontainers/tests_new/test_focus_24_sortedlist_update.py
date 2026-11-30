from sortedcontainers import SortedList
import pytest

def test_update_empty_list():
    """Test updating an empty SortedList."""
    sl = SortedList()
    sl.update([3, 1, 2])
    assert sl == [1, 2, 3]

def test_update_small_values_no_rebuild():
    """Test updating with few values when _maxes is empty (no rebuild path)."""
    sl = SortedList()
    sl.update([5, 3, 1])
    assert sl == [1, 3, 5]

def test_update_many_values_triggers_rebuild():
    """Test updating with many values that triggers rebuild (len(values) * 4 >= self._len)."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.update([10, 20, 30])
    assert sl == [1, 2, 3, 4, 5, 10, 20, 30]

def test_update_just_below_rebuild_threshold():
    """Test updating with values just below rebuild threshold."""
    sl = SortedList(range(10))
    sl.update([50, 60])
    assert sl == [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 50, 60]

def test_update_just_above_rebuild_threshold():
    """Test updating with values just above rebuild threshold."""
    sl = SortedList(range(10))
    sl.update([50, 60, 70])
    assert sl == [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 50, 60, 70]

def test_update_with_duplicates():
    """Test updating with duplicate values."""
    sl = SortedList([1, 2, 3])
    sl.update([2, 2, 2])
    assert sl == [1, 2, 2, 2, 2, 3]

def test_update_with_empty_iterable():
    """Test updating with empty iterable."""
    sl = SortedList([1, 2, 3])
    sl.update([])
    assert sl == [1, 2, 3]

def test_update_preserves_order():
    """Test that update maintains sorted order regardless of input order."""
    sl = SortedList([10, 20, 30])
    sl.update([3, 1, 2, 4, 5])
    assert sl == [1, 2, 3, 4, 5, 10, 20, 30]

def test_update_with_negative_numbers():
    """Test updating with negative numbers."""
    sl = SortedList()
    sl.update([-5, -1, -3, 0, 1])
    assert sl == [-5, -3, -1, 0, 1]

def test_update_with_strings():
    """Test updating with string values."""
    sl = SortedList()
    sl.update(['z', 'a', 'm'])
    assert sl == ['a', 'm', 'z']
