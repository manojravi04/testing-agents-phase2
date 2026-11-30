from sortedcontainers import SortedKeyList
from operator import neg

def test_update_empty_list():
    """Test update on a completely empty SortedKeyList."""
    skl = SortedKeyList(key=neg)
    skl.update([3, 1, 2])
    assert list(skl) == [3, 2, 1]

def test_update_single_element():
    """Test update with a single element."""
    skl = SortedKeyList(key=neg)
    skl.update([42])
    assert list(skl) == [42]

def test_update_empty_iterable():
    """Test update with empty iterable."""
    skl = SortedKeyList(key=neg)
    skl.update([])
    assert list(skl) == []

def test_update_multiple_calls():
    """Test multiple update calls."""
    skl = SortedKeyList(key=neg)
    skl.update([1, 2, 3])
    skl.update([4, 5])
    skl.update([6])
    assert list(skl) == [6, 5, 4, 3, 2, 1]

def test_update_with_large_batch():
    """Test update with many elements at once."""
    skl = SortedKeyList(key=neg)
    skl.update(range(50, 0, -1))
    assert list(skl) == list(range(50, 0, -1))

def test_update_preserves_key_function():
    """Test that key function is preserved after update."""
    skl = SortedKeyList(key=neg)
    skl.add(10)
    skl.update([5, 15])
    assert skl.key == neg
    assert list(skl) == [15, 10, 5]
