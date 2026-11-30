"""Tests for SortedKeyList.irange_key focusing on unchecked lines."""
from operator import neg
from sortedcontainers import SortedKeyList

def test_irange_key_exclusive_max_at_boundary():
    """Test irange_key with exclusive max when max_key >= all keys."""
    sl = SortedKeyList([1, 2, 3, 4, 5], key=lambda x: x)
    result = list(sl.irange_key(min_key=None, max_key=5, inclusive=(True, False)))
    assert result == [1, 2, 3, 4]

def test_irange_key_exclusive_max_with_min():
    """Test irange_key with both min and max, exclusive max at boundary."""
    sl = SortedKeyList([1, 2, 3, 4, 5], key=lambda x: x)
    result = list(sl.irange_key(min_key=2, max_key=5, inclusive=(True, False)))
    assert result == [2, 3, 4]

def test_irange_key_exclusive_max_empty_result():
    """Test irange_key with exclusive max that returns empty."""
    sl = SortedKeyList([1, 2, 3, 4, 5], key=lambda x: x)
    result = list(sl.irange_key(min_key=5, max_key=5, inclusive=(True, False)))
    assert result == []

def test_irange_key_exclusive_max_with_negative():
    """Test irange_key with negative keys and exclusive max."""
    sl = SortedKeyList([-5, -4, -3, -2, -1], key=neg)
    result = list(sl.irange_key(min_key=None, max_key=0, inclusive=(True, False)))
    assert result == []

def test_irange_key_default_inclusive():
    """Test irange_key with default inclusive parameters."""
    sl = SortedKeyList([1, 2, 3, 4, 5], key=lambda x: x)
    result = list(sl.irange_key(min_key=2, max_key=4))
    assert result == [2, 3, 4]

def test_irange_key_reverse_order():
    """Test irange_key with reverse=True."""
    sl = SortedKeyList([1, 2, 3, 4, 5], key=lambda x: x)
    result = list(sl.irange_key(min_key=2, max_key=4, inclusive=(True, True), reverse=True))
    assert result == [4, 3, 2]

def test_irange_key_empty_list():
    """Test irange_key on an empty SortedKeyList."""
    sl = SortedKeyList([], key=lambda x: x)
    result = list(sl.irange_key(min_key=None, max_key=None, inclusive=(True, True)))
    assert result == []

def test_irange_key_single_element():
    """Test irange_key on a single element list."""
    sl = SortedKeyList([5], key=lambda x: x)
    result = list(sl.irange_key(min_key=5, max_key=5, inclusive=(True, True)))
    assert result == [5]
    result = list(sl.irange_key(min_key=5, max_key=5, inclusive=(True, False)))
    assert result == []
