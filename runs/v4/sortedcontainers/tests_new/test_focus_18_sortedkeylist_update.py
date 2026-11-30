"""Tests for SortedKeyList.update focusing on boundary conditions."""
from sortedcontainers import SortedKeyList
from operator import neg

def test_update_empty_iterable():
    """Update with empty iterable should do nothing."""
    skl = SortedKeyList(key=neg)
    skl.update([])
    assert list(skl) == []

def test_update_first_insertion():
    """First update (empty list) should use simple path."""
    skl = SortedKeyList(key=neg)
    skl.update([3, 1, 2])
    assert list(skl) == [3, 2, 1]

def test_update_above_threshold():
    """Test when len(values) * 4 > self._len, should trigger reorganization."""
    skl = SortedKeyList(key=neg)
    skl.add(10)
    skl.update([5])
    assert list(skl) == [10, 5]

def test_update_with_one_value_crosses_threshold():
    """Single value update with empty list crosses threshold."""
    skl = SortedKeyList(key=neg)
    skl.update([42])
    assert list(skl) == [42]

def test_update_multiple_times():
    """Test multiple updates accumulate correctly."""
    skl = SortedKeyList(key=neg)
    skl.update([1, 2, 3])
    skl.update([4, 5, 6])
    skl.update([7, 8, 9])
    assert list(skl) == [9, 8, 7, 6, 5, 4, 3, 2, 1]

def test_update_with_duplicates():
    """Update with duplicate values should keep all instances."""
    skl = SortedKeyList(key=neg)
    skl.update([1, 1, 1])
    assert list(skl) == [1, 1, 1]
