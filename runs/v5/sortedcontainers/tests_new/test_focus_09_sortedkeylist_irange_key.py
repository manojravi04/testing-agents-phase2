from operator import neg
from sortedcontainers import SortedKeyList


def test_irange_key_with_inclusive_max_at_end():
    """Test irange_key when max_key is exactly at the end of the list with inclusive=True."""
    skl = SortedKeyList([1, 2, 3, 4, 5], key=neg)
    # Keys are [-1, -2, -3, -4, -5], sorted: [-5, -4, -3, -2, -1]
    # max_key=-1 with inclusive[1]=True should include 1 (key=-1)
    result = list(skl.irange_key(None, -1, inclusive=(True, True)))
    # Should include all values from min to max inclusive
    assert result == [1, 2, 3, 4, 5]


def test_irange_key_with_inclusive_max_past_end():
    """Test irange_key when max_key is past the end with inclusive=True."""
    skl = SortedKeyList([1, 2, 3, 4, 5], key=neg)
    # Keys are [-1, -2, -3, -4, -5], sorted: [-5, -4, -3, -2, -1]
    # max_key=0 with inclusive[1]=True should include all values (0 > -1)
    result = list(skl.irange_key(None, 0, inclusive=(True, True)))
    # Should include all values
    assert result == [1, 2, 3, 4, 5]


def test_irange_key_with_inclusive_max_at_boundary():
    """Test irange_key when max_key is exactly at a boundary value."""
    skl = SortedKeyList([1, 2, 3, 4, 5], key=neg)
    # Keys are [-1, -2, -3, -4, -5], sorted: [-5, -4, -3, -2, -1]
    # max_key=-2 with inclusive[1]=True should include 2 (key=-2)
    result = list(skl.irange_key(None, -2, inclusive=(True, True)))
    # Should include values with keys -2, -3, -4, -5
    assert result == [2, 3, 4, 5]


def test_irange_key_with_inclusive_max_not_inclusive():
    """Test irange_key with inclusive[1]=False, max_key at boundary."""
    skl = SortedKeyList([1, 2, 3, 4, 5], key=neg)
    # Keys are [-1, -2, -3, -4, -5], sorted: [-5, -4, -3, -2, -1]
    # max_key=-2 with inclusive[1]=False should NOT include 2 (key=-2)
    result = list(skl.irange_key(None, -2, inclusive=(True, False)))
    # Should include values with keys -3, -4, -5 (keys < -2)
    assert result == [3, 4, 5]


def test_irange_key_with_empty_result():
    """Test irange_key when range is empty."""
    skl = SortedKeyList([1, 2, 3], key=neg)
    # Keys are [-1, -2, -3], sorted: [-3, -2, -1]
    # min_key=-1, max_key=-2 with inclusive=(True, True)
    # min_key=-1 corresponds to value 1, max_key=-2 corresponds to value 2
    # Range from -1 to -2 inclusive: should include values with keys in [-2, -1]
    result = list(skl.irange_key(-1, -2, inclusive=(True, True)))
    # Keys -1 and -2 are both in the list
    assert result == [1, 2]


def test_irange_key_reverse_order():
    """Test irange_key with reverse=True."""
    skl = SortedKeyList([1, 2, 3, 4, 5], key=neg)
    # Keys are [-1, -2, -3, -4, -5], sorted: [-5, -4, -3, -2, -1]
    # Range from -4 to -2 inclusive
    result = list(skl.irange_key(-4, -2, inclusive=(True, True), reverse=True))
    # Should yield in reverse order: 4, 3, 2
    assert result == [4, 3, 2]


def test_irange_key_empty_list():
    """Test irange_key on an empty SortedKeyList."""
    skl = SortedKeyList(key=neg)
    result = list(skl.irange_key(-10, 10, inclusive=(True, True)))
    assert result == []


def test_irange_key_single_element():
    """Test irange_key with a single element list."""
    skl = SortedKeyList([42], key=neg)
    # Key is -42
    result = list(skl.irange_key(-50, -30, inclusive=(True, True)))
    # -42 is in range [-50, -30]
    assert result == [42]


def test_irange_key_min_key_at_boundary():
    """Test irange_key with min_key at exact boundary."""
    skl = SortedKeyList([1, 2, 3, 4, 5], key=neg)
    # Keys are [-1, -2, -3, -4, -5], sorted: [-5, -4, -3, -2, -1]
    # min_key=-3 with inclusive[0]=True should include 3 (key=-3)
    result = list(skl.irange_key(-3, None, inclusive=(True, True)))
    # Should include values with keys -3, -2, -1
    assert result == [3, 4, 5]


def test_irange_key_min_key_not_inclusive():
    """Test irange_key with inclusive[0]=False, min_key at boundary."""
    skl = SortedKeyList([1, 2, 3, 4, 5], key=neg)
    # Keys are [-1, -2, -3, -4, -5], sorted: [-5, -4, -3, -2, -1]
    # min_key=-3 with inclusive[0]=False should NOT include 3 (key=-3)
    result = list(skl.irange_key(-3, None, inclusive=(False, True)))
    # Should include values with keys -2, -1 (keys > -3)
    assert result == [4, 5]