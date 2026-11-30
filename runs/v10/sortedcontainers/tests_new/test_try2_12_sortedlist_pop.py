"""Tests for SortedList.pop focusing on unchecked lines and edge cases."""
import pytest
from sortedcontainers import SortedList

def test_pop_with_negative_index_middle():
    """Test pop with negative index that doesn't hit special paths."""
    sl = SortedList('abcdefghij')
    assert sl.pop(-6) == 'e'
    assert list(sl) == ['a', 'b', 'c', 'd', 'f', 'g', 'h', 'i', 'j']

def test_pop_negative_index_3():
    """Test pop(-3) on list with multiple elements in first list."""
    sl = SortedList('abcdefghij')
    assert sl.pop(-3) == 'h'
    assert list(sl) == ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'i', 'j']

def test_pop_after_remove_middle_element():
    """Test pop after removing an element in the middle."""
    sl = SortedList('abcdefghij')
    sl.remove('d')
    assert sl.pop(2) == 'c'
    assert list(sl) == ['a', 'b', 'e', 'f', 'g', 'h', 'i', 'j']

def test_pop_with_floats():
    """Test pop with float values."""
    sl = SortedList([1.1, 2.2, 3.3, 4.4, 5.5])
    assert sl.pop(2) == 3.3
    assert list(sl) == [1.1, 2.2, 4.4, 5.5]

def test_pop_empty_list_after_clear():
    """Test that pop on cleared list raises IndexError."""
    sl = SortedList([1, 2, 3])
    sl.clear()
    with pytest.raises(IndexError):
        sl.pop()

def test_pop_boundary_index_minus_len():
    """Test pop at negative index equal to negative of list length."""
    sl = SortedList('abc')
    assert sl.pop(-3) == 'a'
    assert list(sl) == ['b', 'c']

def test_pop_boundary_index_minus_len_minus_1():
    """Test pop at negative index just past the first element."""
    sl = SortedList('abc')
    assert sl.pop(-2) == 'b'
    assert list(sl) == ['a', 'c']
