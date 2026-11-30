from operator import neg, itemgetter
from sortedcontainers import SortedKeyList

def test_discard_with_multiple_sublists():
    """Test discard when key function creates multiple sublists."""
    key_func = lambda x: x % 3
    sl = SortedKeyList(range(10), key=key_func)
    assert len(sl) == 10
    sl.discard(0)
    assert len(sl) == 9
    assert 0 not in sl
    assert 1 in sl

def test_discard_value_not_in_list():
    """Test discard when value is not a member - should do nothing."""
    sl = SortedKeyList([5, 4, 3, 2, 1], key=neg)
    initial_len = len(sl)
    sl.discard(0)
    assert len(sl) == initial_len
    assert sl == [5, 4, 3, 2, 1]

def test_discard_empty_list():
    """Test discard on empty list - should do nothing."""
    sl = SortedKeyList()
    initial_len = len(sl)
    sl.discard(5)
    assert len(sl) == initial_len
    assert sl == []

def test_discard_with_neg_key_multiple_groups():
    """Test discard with neg key function creating multiple groups."""
    sl = SortedKeyList(range(10, 0, -1), key=neg)
    assert len(sl) == 10
    assert sl == [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
    sl.discard(5)
    assert len(sl) == 9
    assert 5 not in sl

def test_discard_with_mod_key_traversing_sublists():
    """Test discard traverses through multiple sublists."""
    key_func = lambda x: x % 2
    sl = SortedKeyList(range(20), key=key_func)
    sl.discard(0)
    assert 0 not in sl
    assert len(sl) == 19
    sl.discard(1)
    assert 1 not in sl
    assert len(sl) == 18

def test_discard_after_multiple_operations():
    """Test discard after several operations."""
    key_func = lambda x: x % 3
    sl = SortedKeyList(range(15), key=key_func)
    assert len(sl) == 15
    sl.discard(0)
    sl.discard(3)
    sl.discard(6)
    sl.discard(9)
    sl.discard(12)
    for i in range(0, 15, 3):
        assert i not in sl
    assert len(sl) == 10

def test_discard_boundary_case():
    """Test discard at various positions in the sorted list."""
    key_func = lambda x: x % 5
    sl = SortedKeyList(range(10), key=key_func)
    sl.discard(0)
    assert 0 not in sl
    sl.discard(9)
    assert 9 not in sl
    sl.discard(5)
    assert 5 not in sl
