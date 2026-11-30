from sortedcontainers import SortedList
import pytest

def test_getitem_empty_list():
    """Test empty list raises IndexError."""
    sl = SortedList()
    with pytest.raises(IndexError):
        sl[0]

def test_getitem_slice_step_0():
    """Test slice with step 0 raises ValueError."""
    sl = SortedList([1, 2, 3, 4, 5])
    with pytest.raises(ValueError):
        sl[0:5:0]

def test_getitem_index_1_single_element():
    """Test index 1 on single element list."""
    sl = SortedList([1])
    assert sl[0] == 1

def test_getitem_slice_from_end():
    """Test slice from end of list."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    assert sl[-3:] == ['c', 'd', 'e']

def test_getitem_slice_with_negative_step():
    """Test slice with negative step."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    assert sl[-1:-4:-1] == ['e', 'd', 'c']

def test_getitem_index_out_of_range_positive():
    """Test positive index out of range."""
    sl = SortedList([1, 2, 3])
    with pytest.raises(IndexError):
        sl[5]

def test_getitem_index_out_of_range_negative():
    """Test negative index out of range."""
    sl = SortedList([1, 2, 3])
    with pytest.raises(IndexError):
        sl[-5]
