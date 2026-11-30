from sortedcontainers import SortedList

def test_expand_index_after_update():
    """Test that index is maintained correctly after update operation.
    
    The update method may trigger _expand internally.
    """
    sl = SortedList()
    sl._load = 3
    for _ in range(5):
        sl.add(0)
    assert sl._index is not None
    sl.update([0, 0, 0])
    assert len(sl) == 8
    assert sl._index is not None
