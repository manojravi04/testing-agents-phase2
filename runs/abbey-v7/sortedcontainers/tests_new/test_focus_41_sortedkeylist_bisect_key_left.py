from operator import neg, itemgetter
from sortedcontainers import SortedKeyList

def test_bisect_key_left_key_less_than_all():
    """Test bisect_key_left when key is less than all elements."""
    sl = SortedKeyList([5, 10, 15])
    result = sl.bisect_key_left(0)
    assert result == 0

def test_bisect_key_left_key_in_middle():
    """Test bisect_key_left when key is between existing elements."""
    sl = SortedKeyList([1, 5, 10])
    result = sl.bisect_key_left(7)
    assert result == 2

def test_bisect_key_left_duplicate_key():
    """Test bisect_key_left with duplicate key - should return position before existing."""
    sl = SortedKeyList([1, 5, 5, 10])
    result = sl.bisect_key_left(5)
    assert result == 1

def test_bisect_key_left_with_key_function():
    """Test bisect_key_left with a key function (neg)."""
    sl = SortedKeyList([5, 4, 3, 2, 1], key=neg)
    result = sl.bisect_key_left(-1)
    assert result == 4

def test_bisect_key_left_single_element():
    """Test bisect_key_left with single element list."""
    sl = SortedKeyList([5])
    result = sl.bisect_key_left(3)
    assert result == 0
    result = sl.bisect_key_left(5)
    assert result == 0
    result = sl.bisect_key_left(7)
    assert result == 1

def test_bisect_key_left_two_elements():
    """Test bisect_key_left with two element list."""
    sl = SortedKeyList([3, 7])
    result = sl.bisect_key_left(1)
    assert result == 0
    result = sl.bisect_key_left(5)
    assert result == 1
    result = sl.bisect_key_left(3)
    assert result == 0
    result = sl.bisect_key_left(7)
    assert result == 1
    result = sl.bisect_key_left(9)
    assert result == 2
