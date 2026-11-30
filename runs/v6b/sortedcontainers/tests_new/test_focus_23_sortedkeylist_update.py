import pytest
from operator import neg
from sortedcontainers import SortedKeyList

def test_update_empty_list():
    """Test update on an empty SortedKeyList."""
    skl = SortedKeyList(key=neg)
    skl.update([1, 2, 3])
    assert list(skl) == [3, 2, 1]

def test_update_small_existing_list():
    """Test update when len(values) * 4 < self._len (no reorganization)."""
    skl = SortedKeyList(key=neg)
    skl._reset(100)
    skl.add(5)
    skl.add(4)
    skl.add(3)
    skl.update([2, 1, 6])
    assert list(skl) == [6, 5, 4, 3, 2, 1]

def test_update_with_duplicates():
    """Test update with duplicate values."""
    skl = SortedKeyList(key=neg)
    skl.update([1, 2, 1, 3, 2])
    assert list(skl) == [3, 2, 2, 1, 1]

def test_update_preserves_order_after_duplicates():
    """Test that update maintains correct sorted order with duplicates."""
    skl = SortedKeyList(key=neg)
    skl.add(5)
    skl.add(3)
    skl.update([3, 5, 7])
    assert list(skl) == [7, 5, 5, 3, 3]

def test_update_empty_iterable():
    """Test update with an empty iterable."""
    skl = SortedKeyList(key=neg)
    skl.update([])
    assert list(skl) == []

def test_update_single_item():
    """Test update with a single item."""
    skl = SortedKeyList(key=neg)
    skl.add(10)
    skl.update([20])
    assert list(skl) == [20, 10]
