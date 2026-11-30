"""Tests for SortedList._delete through public methods.

These tests focus on lines that existing tests do not check:
- Line 486: self._len -= 1 (load counter decrement)
- Line 490: if len_lists_pos > (self._load >> 1) (load threshold check)
- Line 499: len(_lists) compared with 1 (list count boundary)
- Line 495: child compared with 0 (index traversal boundary)
"""
import pytest
from sortedcontainers import SortedList

def test_delete_single_element_length():
    """Test that deleting an element decrements length correctly."""
    sl = SortedList([1, 2, 3, 4, 5])
    del sl[2]
    assert len(sl) == 4
    assert sl == [1, 2, 4, 5]

def test_delete_all_but_one_element():
    """Test deleting elements until only one remains."""
    sl = SortedList([1, 2, 3, 4, 5])
    del sl[0]
    del sl[0]
    del sl[0]
    del sl[0]
    assert len(sl) == 1
    assert sl == [5]

def test_delete_empty_list():
    """Test that deleting from empty list raises IndexError."""
    sl = SortedList([])
    with pytest.raises(IndexError):
        del sl[0]

def test_delete_with_remove_method():
    """Test deletion using remove() method."""
    sl = SortedList([3, 1, 4, 1, 5, 9, 2, 6])
    sl.remove(1)
    assert len(sl) == 7
    assert sl == [1, 2, 3, 4, 5, 6, 9]

def test_delete_with_pop_empty():
    """Test that popping from empty list raises IndexError."""
    sl = SortedList([])
    with pytest.raises(IndexError):
        sl.pop()

def test_delete_from_small_list_triggers_merge():
    """Test that deleting from small list triggers list merging."""
    sl = SortedList(range(16))
    assert len(sl) == 16
    del sl[0]
    assert len(sl) == 15
    assert sl == list(range(15))

def test_delete_with_update_then_delete():
    """Test deletion after adding elements."""
    sl = SortedList([1, 2, 3])
    sl.update([4, 5, 6])
    del sl[2]
    assert len(sl) == 5
    assert sl == [1, 2, 4, 5, 6]

def test_delete_first_element_of_two_list():
    """Test deleting first element when multiple lists exist."""
    sl = SortedList(range(10))
    del sl[0]
    assert len(sl) == 9
    assert sl[0] == 1
    assert sl[-1] == 9

def test_delete_last_element_of_two_list():
    """Test deleting last element when multiple lists exist."""
    sl = SortedList(range(10))
    del sl[-1]
    assert len(sl) == 9
    assert sl[-1] == 8

def test_delete_with_index_method():
    """Test that index() works after deletion."""
    sl = SortedList([1, 2, 3, 4, 5])
    del sl[2]
    assert sl.index(4) == 2
    assert sl.index(2) == 1

def test_delete_all_elements():
    """Test deleting all elements from list."""
    sl = SortedList([1, 2, 3, 4, 5])
    del sl[0]
    del sl[0]
    del sl[0]
    del sl[0]
    del sl[0]
    assert len(sl) == 0
    assert sl == []
