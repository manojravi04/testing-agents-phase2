import pytest
from sortedcontainers import SortedList

def test_delitem_slice_step_positive_one():
    """Test slice deletion with step=1 (the documented optimized path)."""
    sl = SortedList('abcde')
    del sl[:2]
    assert list(sl) == ['c', 'd', 'e']

def test_delitem_slice_step_two():
    """Test slice deletion with step=2 (not step=1, uses range-based deletion)."""
    sl = SortedList('abcde')
    del sl[0:5:2]
    assert list(sl) == ['b', 'd']

def test_delitem_slice_start_at_zero():
    """Test slice deletion with start=0 (boundary condition for optimization)."""
    sl = SortedList('abcde')
    del sl[0:3]
    assert list(sl) == ['d', 'e']

def test_delitem_slice_start_at_one():
    """Test slice deletion with start=1 (boundary condition, not start=0)."""
    sl = SortedList('abcde')
    del sl[1:4]
    assert list(sl) == ['a', 'e']

def test_delitem_slice_stop_at_length():
    """Test slice deletion with stop at list length (boundary for optimization)."""
    sl = SortedList('abcde')
    del sl[2:]
    assert list(sl) == ['a', 'b']

def test_delitem_slice_stop_before_length():
    """Test slice deletion with stop before list length."""
    sl = SortedList('abcdefghijklmnop')
    del sl[2:6]
    assert list(sl) == ['a', 'b', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p']

def test_delitem_slice_empty_result():
    """Test slice deletion that results in empty list."""
    sl = SortedList('abcde')
    del sl[:]
    assert list(sl) == []

def test_delitem_slice_single_item():
    """Test slice deletion of exactly one item."""
    sl = SortedList('abcde')
    del sl[2:3]
    assert list(sl) == ['a', 'b', 'd', 'e']

def test_delitem_slice_large_optimization():
    """Test slice deletion that exceeds optimization threshold."""
    sl = SortedList(range(100))
    del sl[10:20]
    assert list(sl) == list(range(10)) + list(range(20, 100))

def test_delitem_slice_reverse_step():
    """Test slice deletion with negative step (reverse direction)."""
    sl = SortedList('abcdefghij')
    del sl[8:3:-1]
    assert list(sl) == ['a', 'b', 'c', 'd', 'j']
