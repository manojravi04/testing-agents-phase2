"""Tests for SortedList._pos focusing on unchecked lines and boundary values."""
import pytest
from sortedcontainers import SortedList

def test_pos_boundary_values():
    """Test various boundary values for indexing.
    
    Focus on lines 656 and 664 where idx is compared with 0.
    """
    sl = SortedList(range(10))
    assert sl[0] == 0
    assert sl[9] == 9
    with pytest.raises(IndexError):
        sl[10]
    assert sl[-1] == 9
    assert sl[-9] == 1
    assert sl[-10] == 0
    with pytest.raises(IndexError):
        sl[-11]

def test_pos_empty_list():
    """Test indexing on empty list.
    
    Edge case: list with no elements.
    """
    sl = SortedList()
    with pytest.raises(IndexError):
        sl[0]
    with pytest.raises(IndexError):
        sl[-1]
