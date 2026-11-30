from sortedcontainers import SortedKeyList
import pytest


def test_index_negative_start_minus_one():
    """Test start=-1 maps to last element position."""
    sl = SortedKeyList([1, 2, 3, 4, 5])
    # start=-1 with 5 elements should map to index 4
    assert sl.index(5, start=-1) == 4


def test_index_negative_start_zero():
    """Test start=0 is valid start boundary."""
    sl = SortedKeyList([1, 2, 3, 4, 5])
    # start=0 is the beginning of the list
    assert sl.index(3, start=0) == 2


def test_index_negative_start_one():
    """Test start=1 excludes first element."""
    sl = SortedKeyList([1, 2, 3, 4, 5])
    # start=1 should skip index 0, find 3 at index 2
    assert sl.index(3, start=1) == 2


def test_index_negative_stop_minus_one():
    """Test stop=-1 excludes last element."""
    sl = SortedKeyList([1, 2, 3, 4, 5])
    # stop=-1 with 5 elements should map to index 4 (exclusive)
    # value 4 is at index 3, within range 0-4
    assert sl.index(4, stop=-1) == 3


def test_index_negative_stop_zero():
    """Test stop=0 excludes all elements."""
    sl = SortedKeyList([1, 2, 3, 4, 5])
    # stop=0 means empty range, should raise ValueError
    with pytest.raises(ValueError, match="not in list"):
        sl.index(3, stop=0)


def test_index_negative_stop_one():
    """Test stop=1 excludes all but first element."""
    sl = SortedKeyList([1, 2, 3, 4, 5])
    # stop=1 means only index 0 is valid, 3 is at index 2
    with pytest.raises(ValueError, match="not in list"):
        sl.index(3, stop=1)


def test_index_negative_start_stop():
    """Test both negative start and stop."""
    sl = SortedKeyList([1, 2, 3, 4, 5])
    # start=-2 maps to index 3, stop=-1 maps to index 4 (exclusive)
    # value 4 is at index 3, within range [3, 4)
    assert sl.index(4, start=-2, stop=-1) == 3


def test_index_empty_list():
    """Test index on empty list raises ValueError."""
    sl = SortedKeyList()
    with pytest.raises(ValueError, match="not in list"):
        sl.index(1)


def test_index_value_not_present():
    """Test index raises ValueError when value not in list."""
    sl = SortedKeyList([1, 2, 3])
    with pytest.raises(ValueError, match="not in list"):
        sl.index(5)


def test_index_start_stop_boundary():
    """Test start and stop at full range boundaries."""
    sl = SortedKeyList([1, 2, 3, 4, 5])
    # start=0, stop=5 is full range
    assert sl.index(3, start=0, stop=5) == 2


def test_index_sorted_key_list():
    """Test index with key function on SortedKeyList."""
    from operator import neg
    sl = SortedKeyList([5, 4, 3, 2, 1], key=neg)
    # With key=neg, values are ordered 5, 4, 3, 2, 1
    # index(2) should return 3
    assert sl.index(2) == 3


def test_index_value_in_range():
    """Test value found within start/stop range."""
    sl = SortedKeyList([1, 2, 3, 4, 5])
    # value 3 is at index 2
    # start=0, stop=5 includes index 2
    assert sl.index(3, start=0, stop=5) == 2


def test_index_start_greater_than_stop():
    """Test start > stop raises ValueError."""
    sl = SortedKeyList([1, 2, 3, 4, 5])
    # start=5, stop=0 means invalid range
    with pytest.raises(ValueError, match="not in list"):
        sl.index(3, start=5, stop=0)


def test_index_negative_start_out_of_bounds():
    """Test start=-100 (very negative) is clamped to 0."""
    sl = SortedKeyList([1, 2, 3, 4, 5])
    # start=-100 with 5 elements: -100 + 5 = -95, then clamped to 0
    assert sl.index(3, start=-100) == 2


def test_index_negative_stop_out_of_bounds():
    """Test stop=100 (very large) is clamped to len."""
    sl = SortedKeyList([1, 2, 3, 4, 5])
    # stop=100 with 5 elements is clamped to 5
    assert sl.index(3, stop=100) == 2