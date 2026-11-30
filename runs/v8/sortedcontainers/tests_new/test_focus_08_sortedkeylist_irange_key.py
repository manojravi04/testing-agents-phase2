import pytest
from sortedcontainers import SortedKeyList


def test_irange_key_max_exclusive_beyond_all_keys():
    """Test irange_key when max_key is beyond all keys and max is exclusive.
    
    This tests the code path where max_pos == len(_maxes) and max is exclusive,
    which triggers the unchecked line max_pos += 1.
    
    Expected: empty iterator since no values are in range when max is exclusive
    and max_key is beyond all keys.
    """
    skl = SortedKeyList([1, 2, 3], key=lambda x: x)
    # max_key=5 is beyond all keys, inclusive[1]=False means exclusive max
    # Expected: [] since no values are < 5
    result = list(skl.irange_key(max_key=5, inclusive=(True, False)))
    assert result == []


def test_irange_key_max_exclusive_at_max_key():
    """Test irange_key when max_key equals the maximum key and max is exclusive.
    
    This tests the code path where max_key is at the boundary and max is exclusive.
    
    Expected: all values except the one equal to max_key.
    """
    skl = SortedKeyList([1, 2, 3], key=lambda x: x)
    # max_key=3 equals the maximum, inclusive[1]=False means exclusive max
    # Expected: [1, 2] since 3 is excluded
    result = list(skl.irange_key(max_key=3, inclusive=(True, False)))
    assert result == [1, 2]


def test_irange_key_max_exclusive_empty_list():
    """Test irange_key with empty list when max is exclusive.
    
    Expected: empty iterator for any max_key with exclusive max.
    """
    skl = SortedKeyList([], key=lambda x: x)
    result = list(skl.irange_key(max_key=5, inclusive=(True, False)))
    assert result == []


def test_irange_key_max_exclusive_with_reverse():
    """Test irange_key with reverse=True when max_key is beyond all keys.
    
    This tests the code path with reverse=True and exclusive max beyond all keys.
    
    Expected: empty iterator (no values to reverse).
    """
    skl = SortedKeyList([1, 2, 3], key=lambda x: x)
    # max_key=5 is beyond all keys, inclusive[1]=False, reverse=True
    # Expected: [] since no values are in range
    result = list(skl.irange_key(max_key=5, inclusive=(True, False), reverse=True))
    assert result == []


def test_irange_key_max_exclusive_with_min_key():
    """Test irange_key with both min and max when max is beyond all keys.
    
    Expected: values from min_key up to (but not including) max_key.
    """
    skl = SortedKeyList([1, 2, 3, 4, 5], key=lambda x: x)
    # min_key=3, max_key=10, inclusive[1]=False means exclusive max
    # Expected: [3, 4, 5] since values >= 3 and < 10
    result = list(skl.irange_key(min_key=3, max_key=10, inclusive=(True, False)))
    assert result == [3, 4, 5]


def test_irange_key_max_exclusive_inclusive_max():
    """Test irange_key when max is inclusive but max_key is beyond all keys.
    
    This tests the inclusive max path (different code path than exclusive).
    
    Expected: all values since max_key is beyond all and inclusive.
    """
    skl = SortedKeyList([1, 2, 3], key=lambda x: x)
    # max_key=5 is beyond all keys, inclusive[1]=True means inclusive max
    # Expected: [1, 2, 3] since all values are <= 5
    result = list(skl.irange_key(max_key=5, inclusive=(True, True)))
    assert result == [1, 2, 3]


def test_irange_key_max_exclusive_single_element():
    """Test irange_key with single element list when max is exclusive.
    
    Expected: empty if max_key equals the single element, otherwise the element.
    """
    skl = SortedKeyList([5], key=lambda x: x)
    # max_key=5 equals the element, inclusive[1]=False means exclusive
    # Expected: [] since 5 is excluded
    result = list(skl.irange_key(max_key=5, inclusive=(True, False)))
    assert result == []
    
    # max_key=6 is beyond the element, inclusive[1]=False
    # Expected: [5] since 5 < 6
    result = list(skl.irange_key(max_key=6, inclusive=(True, False)))
    assert result == [5]