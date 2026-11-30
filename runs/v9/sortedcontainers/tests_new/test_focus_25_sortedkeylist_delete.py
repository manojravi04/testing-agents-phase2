from sortedcontainers import SortedKeyList

def test_delete_single_sublist_empty():
    """Test deletion when only one sublist exists and becomes empty."""
    sl = SortedKeyList()
    sl._reset(100)
    sl.add(0)
    assert len(sl._lists) == 1
    assert len(sl._keys) == 1
    assert sl._len == 1
    sl._delete(0, 0)
    assert len(sl._lists) == 0
    assert len(sl._keys) == 0
    assert sl._len == 0
    assert sl._maxes == []
    assert sl._index == []
    assert list(sl) == []

def test_delete_single_sublist_not_empty():
    """Test deletion when only one sublist exists and remains non-empty."""
    sl = SortedKeyList()
    sl._reset(100)
    for i in range(3):
        sl.add(i)
    assert len(sl._lists) == 1
    assert len(sl._keys) == 1
    assert sl._len == 3
    sl._delete(0, 0)
    assert len(sl._lists) == 1
    assert len(sl._keys) == 1
    assert sl._len == 2
    assert sl._maxes == [2]
    assert list(sl) == [1, 2]
