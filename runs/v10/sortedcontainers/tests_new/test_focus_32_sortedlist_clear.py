import pytest
from sortedcontainers import SortedList

def test_clear_basic():
    """Test clear on a non-empty sorted list."""
    sl = SortedList([3, 1, 2])
    sl.clear()
    assert list(sl) == []
    assert len(sl) == 0

def test_clear_empty():
    """Test clear on an already empty list."""
    sl = SortedList()
    sl.clear()
    assert list(sl) == []
    assert len(sl) == 0

def test_clear_after_add():
    """Test clear after adding elements."""
    sl = SortedList()
    sl.add(5)
    sl.add(3)
    sl.add(1)
    sl.clear()
    assert list(sl) == []
    assert len(sl) == 0

def test_clear_after_update():
    """Test clear after update operation."""
    sl = SortedList()
    sl.update([5, 3, 1, 4, 2])
    sl.clear()
    assert list(sl) == []
    assert len(sl) == 0

def test_clear_after_remove():
    """Test clear after some elements have been removed."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.remove(3)
    sl.clear()
    assert list(sl) == []
    assert len(sl) == 0

def test_clear_with_duplicates():
    """Test clear on list with duplicate values."""
    sl = SortedList([1, 1, 2, 2, 3])
    sl.clear()
    assert list(sl) == []
    assert len(sl) == 0

def test_clear_offset():
    """Test that _offset is reset to 0 after clear.
    
    The docstring says clear removes all values. The internal state
    should be completely reset, including _offset which tracks position
    in the sorted list structure.
    """
    sl = SortedList([3, 1, 2])
    sl.clear()
    assert sl._offset == 0
    assert len(sl) == 0
    assert list(sl) == []

def test_clear_after_pop():
    """Test clear after pop operation."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.pop()
    sl.clear()
    assert list(sl) == []
    assert len(sl) == 0
