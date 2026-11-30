from sortedcontainers import SortedList

def test_clear_empty_list():
    """Test clearing an already empty sorted list."""
    sl = SortedList()
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []

def test_clear_single_item():
    """Test clearing a sorted list with one item."""
    sl = SortedList([5])
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []

def test_clear_multiple_items():
    """Test clearing a sorted list with multiple items."""
    sl = SortedList([3, 1, 4, 1, 5, 9, 2, 6])
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []

def test_clear_after_add():
    """Test clearing after adding items."""
    sl = SortedList()
    sl.add(1)
    sl.add(2)
    sl.add(3)
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []

def test_clear_after_update():
    """Test clearing after update."""
    sl = SortedList()
    sl.update([5, 3, 1, 4])
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []

def test_clear_after_remove():
    """Test clearing after removing items."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.remove(3)
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []

def test_clear_after_discard():
    """Test clearing after discarding items."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(3)
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []
