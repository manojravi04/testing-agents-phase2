import pytest
from sortedcontainers import SortedList

def test_delete_via_remove():
    """Test deletion using the remove method."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.remove(3)
    assert sl == [1, 2, 4, 5]

def test_delete_via_pop():
    """Test deletion using the pop method."""
    sl = SortedList([1, 2, 3, 4, 5])
    val = sl.pop()
    assert val == 5
    assert sl == [1, 2, 3, 4]

def test_delete_via_delitem():
    """Test deletion using __delitem__."""
    sl = SortedList([1, 2, 3, 4, 5])
    del sl[2]
    assert sl == [1, 2, 4, 5]

def test_delete_middle_position():
    """Test deleting from the middle of the list."""
    sl = SortedList([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    del sl[5]
    assert sl == [1, 2, 3, 4, 5, 7, 8, 9, 10]

def test_delete_first_position():
    """Test deleting the first element."""
    sl = SortedList([1, 2, 3, 4, 5])
    del sl[0]
    assert sl == [2, 3, 4, 5]

def test_delete_last_position():
    """Test deleting the last element."""
    sl = SortedList([1, 2, 3, 4, 5])
    del sl[4]
    assert sl == [1, 2, 3, 4]

def test_delete_from_empty_list():
    """Test that deleting from an empty list raises IndexError."""
    sl = SortedList([])
    with pytest.raises(IndexError):
        del sl[0]

def test_delete_single_element():
    """Test deleting the only element from a single-element list."""
    sl = SortedList([1])
    del sl[0]
    assert sl == []

def test_delete_after_multiple_adds():
    """Test deletion after adding elements incrementally."""
    sl = SortedList()
    sl.add(1)
    sl.add(2)
    sl.add(3)
    del sl[1]
    assert sl == [1, 3]

def test_delete_with_duplicates():
    """Test deletion when list contains duplicate values."""
    sl = SortedList([1, 1, 1, 1, 1])
    del sl[2]
    assert sl == [1, 1, 1, 1]

def test_delete_via_remove_first():
    """Test removing the first element using remove method."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.remove(1)
    assert sl == [2, 3, 4, 5]

def test_delete_via_remove_last():
    """Test removing the last element using remove method."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.remove(5)
    assert sl == [1, 2, 3, 4]

def test_delete_via_discard_nonexistent():
    """Test discarding a non-existent element does nothing."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(10)
    assert sl == [1, 2, 3, 4, 5]

def test_delete_via_pop_empty():
    """Test popping from an empty list raises IndexError."""
    sl = SortedList([])
    with pytest.raises(IndexError):
        sl.pop()
