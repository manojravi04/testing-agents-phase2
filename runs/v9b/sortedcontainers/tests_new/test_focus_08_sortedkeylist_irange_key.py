"""Tests for SortedKeyList.irange_key focusing on edge cases and unchecked lines."""
from operator import neg
from sortedcontainers import SortedKeyList


def test_irange_key_empty_list():
    """Test irange_key with an empty SortedKeyList."""
    slt = SortedKeyList(key=lambda x: x)
    result = list(slt.irange_key())
    assert result == []


def test_irange_key_no_bounds():
    """Test irange_key with no bounds on a populated list."""
    slt = SortedKeyList([1, 2, 3, 4, 5], key=lambda x: x)
    result = list(slt.irange_key())
    assert result == [1, 2, 3, 4, 5]


def test_irange_key_min_only():
    """Test irange_key with only min_key specified (max defaults to None)."""
    slt = SortedKeyList([1, 2, 3, 4, 5], key=lambda x: x)
    result = list(slt.irange_key(min_key=3))
    assert result == [3, 4, 5]


def test_irange_key_max_only():
    """Test irange_key with only max_key specified (min defaults to None)."""
    slt = SortedKeyList([1, 2, 3, 4, 5], key=lambda x: x)
    result = list(slt.irange_key(max_key=3))
    assert result == [1, 2, 3]


def test_irange_key_with_key_function():
    """Test irange_key with a key function (from docstring example)."""
    slt = SortedKeyList([11, 12, 13, 14, 15], key=neg)
    result = list(slt.irange_key(-14, -12))
    # Keys are [-15, -14, -13, -12, -11], range -14 to -12 inclusive
    # Values with keys in range: 14 (key=-14), 13 (key=-13), 12 (key=-12)
    assert result == [14, 13, 12]


def test_irange_key_inclusive_false_max():
    """Test irange_key with inclusive[1]=False (max exclusive)."""
    slt = SortedKeyList([1, 2, 3, 4, 5], key=lambda x: x)
    # inclusive=(True, False): min inclusive, max exclusive
    result = list(slt.irange_key(min_key=2, max_key=4, inclusive=(True, False)))
    # Values with keys 2, 3 (key 4 is excluded)
    assert result == [2, 3]


def test_irange_key_reverse():
    """Test irange_key with reverse=True."""
    slt = SortedKeyList([1, 2, 3, 4, 5], key=lambda x: x)
    result = list(slt.irange_key(min_key=2, max_key=4, reverse=True))
    # Normal order: [2, 3, 4], reverse: [4, 3, 2]
    assert result == [4, 3, 2]


def test_irange_key_max_exceeds_all_keys_inclusive_false():
    """Test irange_key when max_key exceeds all keys with inclusive[1]=False.
    
    This tests the line: max_pos += 1 when max_pos == len(_maxes)
    when inclusive[1] is False and max_key is greater than all keys.
    """
    slt = SortedKeyList([1, 2, 3, 4, 5], key=lambda x: x)
    # max_key=100 is greater than all keys, inclusive[1]=False
    result = list(slt.irange_key(max_key=100, inclusive=(True, False)))
    # All values should be included since max_key exceeds all keys
    assert result == [1, 2, 3, 4, 5]


def test_irange_key_min_exceeds_all_keys():
    """Test irange_key when min_key exceeds all keys."""
    slt = SortedKeyList([1, 2, 3, 4, 5], key=lambda x: x)
    # min_key=100 is greater than all keys
    result = list(slt.irange_key(min_key=100))
    # No values should be included
    assert result == []


def test_irange_key_both_inclusive_false():
    """Test irange_key with both min and max exclusive."""
    slt = SortedKeyList([1, 2, 3, 4, 5], key=lambda x: x)
    result = list(slt.irange_key(min_key=2, max_key=4, inclusive=(False, False)))
    # Values with keys strictly between 2 and 4: just 3
    assert result == [3]


def test_irange_key_single_element():
    """Test irange_key with a single element list."""
    slt = SortedKeyList([42], key=lambda x: x)
    result = list(slt.irange_key(min_key=40, max_key=50))
    assert result == [42]


def test_irange_key_boundary_exact():
    """Test irange_key with min_key exactly at first element."""
    slt = SortedKeyList([1, 2, 3, 4, 5], key=lambda x: x)
    result = list(slt.irange_key(min_key=1))
    assert result == [1, 2, 3, 4, 5]


def test_irange_key_boundary_exact_max():
    """Test irange_key with max_key exactly at last element."""
    slt = SortedKeyList([1, 2, 3, 4, 5], key=lambda x: x)
    result = list(slt.irange_key(max_key=5))
    assert result == [1, 2, 3, 4, 5]