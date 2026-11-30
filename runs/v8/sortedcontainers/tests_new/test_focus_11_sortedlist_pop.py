from sortedcontainers import SortedList
import pytest

def test_pop_empty_raises():
    """Test that pop on empty list raises IndexError."""
    sl = SortedList()
    with pytest.raises(IndexError, match='pop index out of range'):
        sl.pop()

def test_pop_default_returns_last():
    """Test that pop() with default index=-1 returns last element."""
    sl = SortedList([1, 2, 3, 4, 5])
    val = sl.pop()
    assert val == 5
    assert list(sl) == [1, 2, 3, 4]

def test_pop_negative_two_returns_second_last():
    """Test that pop(-2) returns second to last element."""
    sl = SortedList([1, 2, 3, 4, 5])
    val = sl.pop(-2)
    assert val == 4
    assert list(sl) == [1, 2, 3, 5]

def test_pop_index_out_of_range_positive():
    """Test that pop with positive index out of range raises IndexError."""
    sl = SortedList([1, 2, 3])
    with pytest.raises(IndexError):
        sl.pop(5)

def test_pop_index_out_of_range_negative():
    """Test that pop with negative index out of range raises IndexError."""
    sl = SortedList([1, 2, 3])
    with pytest.raises(IndexError):
        sl.pop(-5)

def test_pop_state_after_multiple():
    """Test state after multiple pops as shown in docstring example."""
    sl = SortedList(['e', 'a', 'c', 'd', 'b'])
    val1 = sl.pop()
    assert val1 == 'e'
    val2 = sl.pop(2)
    assert val2 == 'c'
    assert list(sl) == ['a', 'b', 'd']

def test_pop_single_element():
    """Test pop from single element list."""
    sl = SortedList([42])
    val = sl.pop()
    assert val == 42
    assert list(sl) == []

def test_pop_two_elements():
    """Test pop from two element list."""
    sl = SortedList([1, 2])
    val = sl.pop()
    assert val == 2
    assert list(sl) == [1]
    val = sl.pop()
    assert val == 1
    assert list(sl) == []

def test_pop_with_string_values():
    """Test pop with string values (from docstring example)."""
    sl = SortedList(['e', 'a', 'c', 'd', 'b'])
    assert sl.pop() == 'e'
    assert sl.pop(2) == 'c'
    assert list(sl) == ['a', 'b', 'd']

def test_pop_boundary_zero_positive():
    """Test pop at boundary index 0 with positive index."""
    sl = SortedList([10, 20, 30, 40])
    val = sl.pop(0)
    assert val == 10
    assert list(sl) == [20, 30, 40]

def test_pop_boundary_zero_negative():
    """Test pop at boundary index 0 with negative index."""
    sl = SortedList([10, 20, 30, 40])
    val = sl.pop(-1)
    assert val == 40
    assert list(sl) == [10, 20, 30]

def test_pop_boundary_one():
    """Test pop at index 1 (second element)."""
    sl = SortedList([10, 20, 30, 40])
    val = sl.pop(1)
    assert val == 20
    assert list(sl) == [10, 30, 40]

def test_pop_boundary_negative_two():
    """Test pop at index -2 (second to last)."""
    sl = SortedList([10, 20, 30, 40])
    val = sl.pop(-2)
    assert val == 30
    assert list(sl) == [10, 20, 40]
