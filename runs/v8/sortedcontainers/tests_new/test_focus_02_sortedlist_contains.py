from sortedcontainers import SortedList

def test_contains_single_element():
    """Test contains with single element list."""
    sl = SortedList([5])
    assert 5 in sl
    assert 6 not in sl
    assert 4 not in sl
    assert 0 not in sl
    assert 10 not in sl

def test_contains_boundary_values():
    """Test contains at boundary values - just below, at, and just above limits."""
    sl = SortedList([1, 2, 3, 4, 5])
    assert 0 not in sl
    assert 1 in sl
    assert 2 in sl
    assert 3 in sl
    assert 4 in sl
    assert 5 in sl
    assert 6 not in sl
    assert 7 not in sl

def test_contains_after_remove():
    """Test contains after removing elements."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.remove(3)
    assert 3 not in sl
    assert 1 in sl
    assert 2 in sl
    assert 4 in sl
    assert 5 in sl
    assert 0 not in sl
    assert 6 not in sl

def test_contains_after_discard():
    """Test contains after discarding elements."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(3)
    assert 3 not in sl
    assert 1 in sl
    assert 2 in sl
    assert 4 in sl
    assert 5 in sl
    assert 0 not in sl
    assert 6 not in sl

def test_contains_after_update():
    """Test contains after update operation."""
    sl = SortedList([1, 2, 3])
    sl.update([4, 5, 6])
    assert 1 in sl
    assert 2 in sl
    assert 3 in sl
    assert 4 in sl
    assert 5 in sl
    assert 6 in sl
    assert 0 not in sl
    assert 7 not in sl
