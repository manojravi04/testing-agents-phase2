from sortedcontainers import SortedList
import pytest

def test_delitem_single_element():
    """Test deleting a single element at index 2."""
    sl = SortedList([1, 2, 3, 4, 5])
    del sl[2]
    assert list(sl) == [1, 2, 4, 5]

def test_delitem_slice_from_start():
    """Test deleting a slice from the start (start == 0)."""
    sl = SortedList([1, 2, 3, 4, 5])
    del sl[:2]
    assert list(sl) == [3, 4, 5]

def test_delitem_slice_to_end():
    """Test deleting a slice to the end (stop == len)."""
    sl = SortedList([1, 2, 3, 4, 5])
    del sl[3:]
    assert list(sl) == [1, 2, 3]

def test_delitem_slice_middle():
    """Test deleting a slice from the middle."""
    sl = SortedList([1, 2, 3, 4, 5])
    del sl[1:4]
    assert list(sl) == [1, 5]

def test_delitem_slice_with_step():
    """Test deleting a slice with step > 1."""
    sl = SortedList([1, 2, 3, 4, 5])
    del sl[::2]
    assert list(sl) == [2, 4]

def test_delitem_slice_step_one_empty():
    """Test deleting slice with step == 1 but start >= stop (not start < stop)."""
    sl = SortedList([1, 2, 3, 4, 5])
    del sl[3:2]
    assert list(sl) == [1, 2, 3, 4, 5]

def test_delitem_slice_all():
    """Test deleting entire list (start == 0 and stop == len)."""
    sl = SortedList([1, 2, 3, 4, 5])
    del sl[:]
    assert list(sl) == []

def test_delitem_out_of_range():
    """Test deleting out of range index raises IndexError."""
    sl = SortedList([1, 2, 3, 4, 5])
    with pytest.raises(IndexError):
        del sl[10]

def test_delitem_empty_list():
    """Test deleting from empty list raises IndexError."""
    sl = SortedList([])
    with pytest.raises(IndexError):
        del sl[0]

def test_delitem_slice_step_one_large_delete():
    """Test deleting large slice with step == 1 triggers optimization."""
    sl = SortedList(range(100))
    del sl[10:90]
    assert list(sl) == list(range(10)) + list(range(90, 100))
