from sortedcontainers import SortedList

def test_negative_index_just_past_last_list_boundary():
    """Test negative index just past the boundary of the last list.
    
    When (-idx) > last_len, the condition (-idx) <= last_len is False.
    This tests the wrap-around behavior to earlier lists.
    
    For a list with 3 sublists and last_len = 3, index -4 should wrap
    to the second-to-last list.
    """
    sl = SortedList(range(100))
    assert sl[-4] == 96

def test_negative_index_first_element():
    """Test negative index at the first element of the list."""
    sl = SortedList([1, 2, 3, 4, 5])
    assert sl[-1] == 5
    assert sl[-2] == 4

def test_negative_index_middle_of_list():
    """Test negative index in the middle of the list."""
    sl = SortedList([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    assert sl[-1] == 10
    assert sl[-5] == 6
    assert sl[-6] == 4

def test_negative_index_after_add():
    """Test negative indexing after adding elements."""
    sl = SortedList([1, 2, 3])
    sl.add(4)
    sl.add(5)
    assert sl[-1] == 5
    assert sl[-2] == 4
    assert sl[-3] == 3

def test_negative_index_after_update():
    """Test negative indexing after update operation."""
    sl = SortedList([1, 2, 3])
    sl.update([4, 5, 6, 7])
    assert sl[-1] == 7
    assert sl[-4] == 4
    assert sl[-5] == 3

def test_negative_index_after_remove():
    """Test negative indexing after remove operation."""
    sl = SortedList([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    sl.remove(10)
    assert sl[-1] == 9
    assert sl[-2] == 8
