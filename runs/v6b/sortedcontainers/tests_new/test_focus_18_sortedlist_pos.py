from sortedcontainers import SortedList
import pytest

def test_pos_index_zero():
    """Test index 0 (boundary value)."""
    sl = SortedList([1, 2, 3, 4, 5])
    assert sl[0] == 1

def test_pos_index_one():
    """Test index 1 (boundary value)."""
    sl = SortedList([1, 2, 3, 4, 5])
    assert sl[1] == 2

def test_pos_index_empty_list():
    """Test indexing empty sorted list."""
    sl = SortedList()
    with pytest.raises(IndexError, match='list index out of range'):
        sl[0]

def test_pos_index_out_of_range():
    """Test index out of range."""
    sl = SortedList([1, 2, 3])
    with pytest.raises(IndexError, match='list index out of range'):
        sl[3]

def test_pos_index_at_len():
    """Test index exactly at len (should raise IndexError)."""
    sl = SortedList([1, 2, 3])
    with pytest.raises(IndexError, match='list index out of range'):
        sl[len(sl)]
