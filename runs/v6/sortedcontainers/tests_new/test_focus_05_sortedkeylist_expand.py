"""Tests for SortedKeyList._expand focusing on unchecked lines."""
from sortedcontainers import SortedKeyList
from operator import itemgetter

def test_expand_maintains_sort_order_after_split():
    """Test that list remains correctly sorted after split.
    
    After _expand splits a sublist, the overall order must be preserved.
    """
    sl = SortedKeyList(key=itemgetter(0))
    for i in range(75):
        sl.add((i, i))
    items = list(sl)
    for idx in range(len(items) - 1):
        assert items[idx][0] <= items[idx + 1][0]
    assert sl._len == 75

def test_expand_with_negative_values():
    """Test _expand with negative values.
    
    Split should work correctly with negative numbers.
    """
    sl = SortedKeyList(key=itemgetter(0))
    for i in range(-35, 35):
        sl.add((i, i))
    assert sl._len == 70
    items = list(sl)
    for idx in range(len(items) - 1):
        assert items[idx][0] <= items[idx + 1][0]

def test_expand_empty_list_no_split():
    """Test that empty list doesn't trigger split.
    
    An empty list should remain empty and not split.
    """
    sl = SortedKeyList(key=itemgetter(0))
    assert len(sl._lists) == 0
    assert sl._len == 0
