import pytest
from sortedcontainers import SortedList

def test_pos_negative_index_just_inside_boundary():
    """Test negative index when -idx is less than last_len.
    
    For a SortedList with 5 elements, last_len = 5.
    With idx = -4, we have -idx = 4, and 4 <= 5 is True.
    We return (0, 1) since last_len + idx = 5 + (-4) = 1.
    """
    sl = SortedList([1, 2, 3, 4, 5])
    result = sl._pos(-4)
    assert result == (0, 1)

def test_pos_negative_index_just_past_boundary():
    """Test negative index when -idx exceeds last_len.
    
    For a SortedList with 5 elements, last_len = 5.
    With idx = -6, we have -idx = 6, and 6 <= 5 is False.
    Then idx += len(self._len) = -6 + 5 = -1.
    Since idx < 0, we raise IndexError.
    """
    sl = SortedList([1, 2, 3, 4, 5])
    with pytest.raises(IndexError, match='list index out of range'):
        sl._pos(-6)

def test_pos_negative_index_zero():
    """Test negative zero index.
    
    For a SortedList with 5 elements, last_len = 5.
    With idx = 0, the condition idx < 0 is False.
    We then check idx < len(self._lists[0]), which is 0 < 5 = True.
    We return (0, 0).
    """
    sl = SortedList([1, 2, 3, 4, 5])
    result = sl._pos(0)
    assert result == (0, 0)

def test_pos_positive_index_boundary():
    """Test positive index at the boundary (last element).
    
    For a SortedList with 5 elements, len(self._lists[0]) = 5.
    With idx = 4, we have idx < 5 = True.
    We return (0, 4).
    """
    sl = SortedList([1, 2, 3, 4, 5])
    result = sl._pos(4)
    assert result == (0, 4)

def test_pos_positive_index_out_of_range():
    """Test positive index beyond the list length.
    
    For a SortedList with 5 elements, len(self._lists[0]) = 5.
    With idx = 5, we have idx >= 5 = True.
    We raise IndexError.
    """
    sl = SortedList([1, 2, 3, 4, 5])
    with pytest.raises(IndexError, match='list index out of range'):
        sl._pos(5)

def test_pos_empty_sortedlist():
    """Test _pos with empty SortedList.
    
    For an empty SortedList, len(self._lists[0]) = 0.
    With idx = 0, we have idx >= 0 = True and idx >= len(self._len) = 0 = True.
    We raise IndexError.
    """
    sl = SortedList()
    with pytest.raises(IndexError, match='list index out of range'):
        sl._pos(0)
