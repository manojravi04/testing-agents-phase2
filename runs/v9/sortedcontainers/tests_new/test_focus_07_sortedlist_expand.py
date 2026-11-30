from sortedcontainers import SortedList

def test_expand_after_add():
    """Test _expand behavior after adding elements."""
    sl = SortedList([1, 2, 3])
    sl.add(4)
    sl._expand(0)
    assert sl == SortedList([1, 2, 3, 4])

def test_expand_after_update():
    """Test _expand behavior after update."""
    sl = SortedList([1, 2, 3])
    sl.update([4, 5])
    sl._expand(0)
    assert sl == SortedList([1, 2, 3, 4, 5])
