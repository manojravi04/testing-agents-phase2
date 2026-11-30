from operator import neg
from sortedcontainers import SortedKeyList

def test_add_to_empty_list():
    """Test adding to an empty list - exercises the else branch when _maxes is empty."""
    skl = SortedKeyList(key=neg)
    skl.add(5)
    assert list(skl) == [5]
    assert skl._len == 1

def test_add_first_value_sets_maxes():
    """Test that first value creates _maxes and _lists."""
    skl = SortedKeyList(key=neg)
    skl.add(10)
    assert len(skl._maxes) == 1
    assert len(skl._lists) == 1
    assert skl._maxes == [-10]
    assert skl._lists == [[10]]

def test_add_value_equal_to_max():
    """Test adding value with key equal to existing max."""
    skl = SortedKeyList(key=neg)
    skl.add(5)
    skl.add(5)
    assert list(skl) == [5, 5]
    assert skl._len == 2

def test_add_many_values():
    """Test adding many values to ensure internal state is correct."""
    skl = SortedKeyList(key=neg)
    for i in range(10):
        skl.add(i)
    assert list(skl) == list(range(9, -1, -1))
    assert skl._len == 10
