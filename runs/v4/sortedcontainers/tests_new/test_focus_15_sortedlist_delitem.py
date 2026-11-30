from sortedcontainers import SortedList
import pytest

def test_delitem_single_element():
    """Test deleting a single element by index."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    del sl[2]
    assert sl == SortedList(['a', 'b', 'd', 'e'])

def test_delitem_slice_to_end():
    """Test deleting to the end of the list (stop=len)."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    del sl[2:]
    assert sl == SortedList(['a', 'b'])

def test_delitem_slice_middle():
    """Test deleting from the middle of the list."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e', 'f', 'g'])
    del sl[2:5]
    assert sl == SortedList(['a', 'b', 'f', 'g'])

def test_delitem_slice_with_step():
    """Test deleting with step=2."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e', 'f', 'g'])
    del sl[::2]
    assert sl == SortedList(['b', 'd', 'f'])

def test_delitem_slice_empty_result():
    """Test deleting that results in empty list."""
    sl = SortedList(['a', 'b', 'c'])
    del sl[:]
    assert sl == SortedList([])

def test_delitem_slice_negative_index():
    """Test deleting using negative indices."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    del sl[-2:]
    assert sl == SortedList(['a', 'b', 'c'])

def test_delitem_slice_out_of_range():
    """Test deleting with slice indices out of range."""
    sl = SortedList(['a', 'b', 'c'])
    del sl[10:20]
    assert sl == SortedList(['a', 'b', 'c'])

def test_delitem_index_error():
    """Test that IndexError is raised for out-of-range index."""
    sl = SortedList(['a', 'b', 'c'])
    with pytest.raises(IndexError):
        del sl[10]

def test_delitem_slice_index_error():
    """Test that IndexError is raised for out-of-range slice."""
    sl = SortedList(['a', 'b', 'c'])
    with pytest.raises(IndexError):
        del sl[10:]
