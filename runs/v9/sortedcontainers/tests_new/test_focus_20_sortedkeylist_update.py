from operator import neg, itemgetter
from sortedcontainers import SortedKeyList

def test_update_empty_list():
    """Test update on empty SortedKeyList."""
    skl = SortedKeyList(key=neg)
    skl.update([3, 1, 2])
    assert list(skl) == [3, 2, 1]
    assert skl.key == neg

def test_update_small_list():
    """Test update when values are small relative to existing length."""
    skl = SortedKeyList(key=neg)
    skl._reset(10)
    skl.add(1)
    skl.add(2)
    skl.update([3, 4, 5])
    assert list(skl) == [5, 4, 3, 2, 1]

def test_update_large_list():
    """Test update when values are large relative to existing length."""
    skl = SortedKeyList(key=neg)
    skl.add(10)
    skl.update(range(10, 20))
    expected = [19, 18, 17, 16, 15, 14, 13, 12, 11, 10, 10]
    assert list(skl) == expected

def test_update_boundary_condition():
    """Test update at the boundary where condition changes behavior."""
    skl = SortedKeyList(key=neg)
    for i in range(20):
        skl.add(i)
    assert len(skl) == 20
    skl.update([20, 21, 22, 23, 24])
    expected = list(range(24, -1, -1))
    assert list(skl) == expected

def test_update_single_element():
    """Test update with a single element."""
    skl = SortedKeyList(key=neg)
    skl.add(5)
    skl.update([3])
    assert list(skl) == [5, 3]

def test_update_multiple_batches():
    """Test update with many elements that may create multiple batches."""
    skl = SortedKeyList(key=neg)
    skl.update(range(100))
    expected = list(range(99, -1, -1))
    assert list(skl) == expected
    assert len(skl) == 100

def test_update_after_clear():
    """Test update on a list that was cleared."""
    skl = SortedKeyList(key=neg)
    for i in range(10):
        skl.add(i)
    assert len(skl) == 10
    skl.clear()
    assert len(skl) == 0
    assert skl._lists == []
    assert skl._keys == []
    assert skl._maxes == []
    skl.update([5, 1, 3])
    assert list(skl) == [5, 3, 1]
