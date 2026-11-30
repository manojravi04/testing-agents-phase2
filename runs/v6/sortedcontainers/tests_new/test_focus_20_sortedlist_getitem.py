from sortedcontainers import SortedList
import pytest

def test_getitem_second_to_last_with_negative_two():
    """Test accessing second to last element with index -2."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    assert sl[-2] == 'd'

def test_getitem_third_to_last_with_negative_three():
    """Test accessing third to last element with index -3."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    assert sl[-3] == 'c'

def test_getitem_empty_list_raises_index_error():
    """Test accessing empty list raises IndexError."""
    sl = SortedList()
    with pytest.raises(IndexError):
        sl[0]
    with pytest.raises(IndexError):
        sl[-1]

def test_getitem_single_element_list():
    """Test accessing single element list with 0 and -1."""
    sl = SortedList(['a'])
    assert sl[0] == 'a'
    assert sl[-1] == 'a'

def test_getitem_list_with_duplicates():
    """Test accessing list with duplicate values using negative indices."""
    sl = SortedList([1, 1, 1, 1, 1])
    assert sl[-1] == 1
    assert sl[-2] == 1
    assert sl[-3] == 1

def test_getitem_negative_index_out_of_range():
    """Test accessing negative index out of range raises IndexError."""
    sl = SortedList(['a', 'b', 'c'])
    with pytest.raises(IndexError):
        sl[-10]

def test_getitem_slice_with_negative_step():
    """Test slice with negative step returns reversed list."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    assert sl[::-1] == ['e', 'd', 'c', 'b', 'a']

def test_getitem_slice_with_step_zero():
    """Test slice with step=0 raises ValueError."""
    sl = SortedList(['a', 'b', 'c'])
    with pytest.raises(ValueError):
        sl[0:3:0]

def test_getitem_slice_with_step_two_reversed():
    """Test slice with step=2 and reversed order."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e', 'f'])
    assert sl[::-2] == ['f', 'd', 'b']

def test_getitem_slice_empty_result():
    """Test slice that returns empty list."""
    sl = SortedList(['a', 'b', 'c'])
    assert sl[5:10] == []
    assert sl[10:15] == []
    assert sl[5:5] == []
