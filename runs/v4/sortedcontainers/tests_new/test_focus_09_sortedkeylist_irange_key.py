"""Tests for SortedKeyList.irange_key focusing on boundary cases."""
from operator import neg
from sortedcontainers import SortedKeyList


def test_irange_key_empty_list():
    """irange_key on empty list should return empty iterator."""
    slt = SortedKeyList()
    result = list(slt.irange_key(0, 10))
    assert result == []


def test_irange_key_min_key_out_of_bounds():
    """irange_key with min_key larger than all keys should return empty."""
    slt = SortedKeyList([1, 2, 3, 4, 5])
    result = list(slt.irange_key(10, 20))
    assert result == []


def test_irange_key_max_key_out_of_bounds():
    """irange_key with max_key smaller than all keys should return empty."""
    slt = SortedKeyList([1, 2, 3, 4, 5])
    result = list(slt.irange_key(0, -1))
    assert result == []


def test_irange_key_inclusive_max_key_at_boundary():
    """irange_key with inclusive max_key should include that key."""
    slt = SortedKeyList([1, 2, 3, 4, 5])
    result = list(slt.irange_key(1, 5, inclusive=(True, True)))
    assert result == [1, 2, 3, 4, 5]


def test_irange_key_exclusive_max_key_at_boundary():
    """irange_key with exclusive max_key should not include that key."""
    slt = SortedKeyList([1, 2, 3, 4, 5])
    result = list(slt.irange_key(1, 5, inclusive=(True, False)))
    assert result == [1, 2, 3, 4]


def test_irange_key_min_key_exclusive():
    """irange_key with exclusive min_key should start after that key."""
    slt = SortedKeyList([1, 2, 3, 4, 5])
    result = list(slt.irange_key(3, 10, inclusive=(False, True)))
    assert result == [4, 5]


def test_irange_key_both_exclusive():
    """irange_key with both exclusive boundaries."""
    slt = SortedKeyList([1, 2, 3, 4, 5])
    result = list(slt.irange_key(2, 4, inclusive=(False, False)))
    assert result == [3]


def test_irange_key_with_key_function():
    """irange_key with key function (from docstring example)."""
    skl = SortedKeyList([11, 12, 13, 14, 15], key=neg)
    result = list(skl.irange_key(-14, -12))
    assert result == [14, 13, 12]


def test_irange_key_single_element():
    """irange_key on single element list."""
    slt = SortedKeyList([42])
    result = list(slt.irange_key(40, 50))
    assert result == [42]


def test_irange_key_no_matches():
    """irange_key when range contains no elements."""
    slt = SortedKeyList([1, 5, 10])
    result = list(slt.irange_key(2, 4))
    assert result == []


def test_irange_key_exact_match():
    """irange_key when range matches exactly one element."""
    slt = SortedKeyList([1, 5, 10])
    result = list(slt.irange_key(5, 5, inclusive=(True, True)))
    assert result == [5]


def test_irange_key_reverse_order():
    """irange_key with reverse=True yields in reverse order."""
    slt = SortedKeyList([1, 2, 3, 4, 5])
    result = list(slt.irange_key(1, 5, reverse=True))
    assert result == [5, 4, 3, 2, 1]


def test_irange_key_min_exclusive_at_start():
    """irange_key with exclusive min at start of list."""
    slt = SortedKeyList([1, 2, 3, 4, 5])
    result = list(slt.irange_key(1, 10, inclusive=(False, True)))
    assert result == [2, 3, 4, 5]