import pytest
from sortedcontainers import SortedList

def test_index_one():
    """Test index 1.
    
    This tests boundary value 1.
    """
    sl = SortedList([3, 1, 2])
    assert sl[1] == 2

def test_index_last():
    """Test index at the last position.
    
    This tests accessing the final element.
    """
    sl = SortedList([3, 1, 2])
    assert sl[2] == 3

def test_large_list_negative_index():
    """Test negative index with a larger list.
    
    Creates a list with enough elements to trigger tree traversal.
    This exercises the full _pos logic including tree traversal.
    """
    sl = SortedList(list(range(100)))
    assert sl[-1] == 99
    assert sl[-10] == 90

def test_large_list_zero_index():
    """Test index 0 with a larger list.
    
    This tests the boundary case of index 0 after tree traversal.
    """
    sl = SortedList(list(range(100)))
    assert sl[0] == 0
