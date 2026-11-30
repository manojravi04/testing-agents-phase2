"""Tests for SortedList.pop focusing on unchecked lines."""
import pytest
from sortedcontainers import SortedList

def test_pop_default_index():
    """Test pop() with default index -1 (last element)."""
    sl = SortedList('abcde')
    assert sl.pop() == 'e'
    assert list(sl) == ['a', 'b', 'c', 'd']

def test_pop_index_0():
    """Test pop(0) - first element."""
    sl = SortedList('abcde')
    assert sl.pop(0) == 'a'
    assert list(sl) == ['b', 'c', 'd', 'e']

def test_pop_negative_index_1():
    """Test pop(-1) - last element using negative index."""
    sl = SortedList('abcde')
    assert sl.pop(-1) == 'e'
    assert list(sl) == ['a', 'b', 'c', 'd']

def test_pop_negative_index_2():
    """Test pop(-2) - second to last element."""
    sl = SortedList('abcde')
    assert sl.pop(-2) == 'd'
    assert list(sl) == ['a', 'b', 'c', 'e']

def test_pop_empty_raises_indexerror():
    """Test pop on empty list raises IndexError."""
    sl = SortedList()
    with pytest.raises(IndexError):
        sl.pop()

def test_pop_index_out_of_range_positive():
    """Test pop with positive index out of range."""
    sl = SortedList('abc')
    with pytest.raises(IndexError):
        sl.pop(3)

def test_pop_index_out_of_range_negative():
    """Test pop with negative index out of range."""
    sl = SortedList('abc')
    with pytest.raises(IndexError):
        sl.pop(-4)

def test_pop_with_duplicates():
    """Test pop with duplicate values."""
    sl = SortedList([1, 1, 1, 2, 2])
    assert sl.pop(1) == 1
    assert list(sl) == [1, 1, 2, 2]

def test_pop_boundary_index_0():
    """Test pop at index boundary values around 0."""
    sl = SortedList('abc')
    assert sl.pop(0) == 'a'
    assert list(sl) == ['b', 'c']

def test_pop_boundary_negative_1():
    """Test pop at negative index boundary around -1."""
    sl = SortedList('abc')
    assert sl.pop(-1) == 'c'
    assert list(sl) == ['a', 'b']

def test_pop_large_list():
    """Test pop on larger list."""
    sl = SortedList(range(100))
    assert sl.pop(50) == 50
    assert sl[49] == 49
    assert sl[50] == 51
