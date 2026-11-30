from sortedcontainers import SortedList

def test_delete_from_middle_of_single_list():
    """Test deletion from middle of a single list."""
    sl = SortedList([1, 2, 3, 4, 5])
    del sl[2]
    assert sl == [1, 2, 4, 5]
    assert len(sl) == 4

def test_delete_from_end_of_single_list():
    """Test deletion from end of a single list."""
    sl = SortedList([1, 2, 3, 4, 5])
    del sl[-1]
    assert sl == [1, 2, 3, 4]
    assert len(sl) == 4

def test_delete_discard_method():
    """Test deletion using discard method."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(3)
    assert sl == [1, 2, 4, 5]
    assert len(sl) == 4

def test_delete_removes_correct_value():
    """Test that deletion removes the correct sorted value."""
    sl = SortedList(['z', 'a', 'm', 'b'])
    sl.remove('a')
    assert sl == ['b', 'm', 'z']
    assert len(sl) == 3

def test_delete_preserves_order():
    """Test that deletion preserves sorted order."""
    sl = SortedList([1, 3, 5, 7, 9])
    del sl[2]
    assert sl == [1, 3, 7, 9]
    assert all((sl[i] <= sl[i + 1] for i in range(len(sl) - 1)))
