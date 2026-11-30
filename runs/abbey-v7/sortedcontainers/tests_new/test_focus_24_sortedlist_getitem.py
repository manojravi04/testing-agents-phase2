from sortedcontainers import SortedList
import pytest

def test_empty_list_index():
    """Test indexing empty list - should raise IndexError."""
    sl = SortedList()
    with pytest.raises(IndexError, match='list index out of range'):
        sl[0]

def test_slice_full_range():
    """Test slice covering entire list - exercises whole slice optimization."""
    sl = SortedList('abcde')
    result = sl[0:5]
    assert result == ['a', 'b', 'c', 'd', 'e']

def test_slice_negative_step_range():
    """Test slice with negative step covering range."""
    sl = SortedList('abcde')
    result = sl[-1:-5:-1]
    assert result == ['e', 'd', 'c', 'b']

def test_index_boundary_one():
    """Test index at boundary value 1."""
    sl = SortedList('abcde')
    assert sl[1] == 'b'
    assert sl[-2] == 'd'

def test_slice_start_negative_one():
    """Test slice starting at -1."""
    sl = SortedList('abcde')
    result = sl[-1:]
    assert result == ['e']
