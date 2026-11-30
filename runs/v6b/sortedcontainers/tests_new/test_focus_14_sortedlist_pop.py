import pytest
from sortedcontainers import SortedList


def test_pop_default_index():
    """Test pop() with default index -1 (last element)."""
    sl = SortedList([1, 2, 3, 4, 5])
    result = sl.pop()
    assert result == 5
    assert sl == [1, 2, 3, 4]


def test_pop_first_index():
    """Test pop(0) removes first element."""
    sl = SortedList([1, 2, 3, 4, 5])
    result = sl.pop(0)
    assert result == 1
    assert sl == [2, 3, 4, 5]


def test_pop_middle_index():
    """Test pop(2) removes element at index 2."""
    sl = SortedList([1, 2, 3, 4, 5])
    result = sl.pop(2)
    assert result == 3
    assert sl == [1, 2, 4, 5]


def test_pop_negative_index():
    """Test pop(-2) removes second to last element."""
    sl = SortedList([1, 2, 3, 4, 5])
    result = sl.pop(-2)
    assert result == 4
    assert sl == [1, 2, 3, 5]


def test_pop_empty_raises():
    """Test pop() on empty list raises IndexError."""
    sl = SortedList([])
    with pytest.raises(IndexError):
        sl.pop()


def test_pop_out_of_range():
    """Test pop(100) on small list raises IndexError."""
    sl = SortedList([1, 2, 3])
    with pytest.raises(IndexError):
        sl.pop(100)


def test_pop_boundary_index_0():
    """Test pop(0) on single element list."""
    sl = SortedList([42])
    result = sl.pop(0)
    assert result == 42
    assert sl == []


def test_pop_boundary_index_1():
    """Test pop(1) on two element list removes second element."""
    sl = SortedList([1, 2])
    result = sl.pop(1)
    assert result == 2
    assert sl == [1]


def test_pop_boundary_negative_1():
    """Test pop(-1) on two element list removes last element."""
    sl = SortedList([1, 2])
    result = sl.pop(-1)
    assert result == 2
    assert sl == [1]


def test_pop_boundary_negative_2():
    """Test pop(-2) on two element list removes first element."""
    sl = SortedList([1, 2])
    result = sl.pop(-2)
    assert result == 1
    assert sl == [2]


def test_pop_index_1_three_elements():
    """Test pop(1) on three element list (boundary for first list)."""
    sl = SortedList([1, 2, 3])
    result = sl.pop(1)
    assert result == 2
    assert sl == [1, 3]


def test_pop_negative_1_three_elements():
    """Test pop(-1) on three element list."""
    sl = SortedList([1, 2, 3])
    result = sl.pop(-1)
    assert result == 3
    assert sl == [1, 2]


def test_pop_negative_2_three_elements():
    """Test pop(-2) on three element list."""
    sl = SortedList([1, 2, 3])
    result = sl.pop(-2)
    assert result == 2
    assert sl == [1, 3]


def test_pop_index_0_after_pop():
    """Test pop(0) after previous pop operation."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.pop(0)  # removes 1
    sl.pop(0)  # removes 2
    result = sl.pop(0)
    assert result == 3
    assert sl == [4, 5]