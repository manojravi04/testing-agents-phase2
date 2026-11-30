import pytest
from sortedcontainers import SortedList

def test_pop_empty_raises():
    """Test that pop on empty list raises IndexError."""
    sl = SortedList()
    with pytest.raises(IndexError, match='pop index out of range'):
        sl.pop()

def test_pop_default_index_removes_last():
    """Test pop() with default index=-1 removes and returns last element."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    val = sl.pop()
    assert val == 'e'
    assert sl == ['a', 'b', 'c', 'd']

def test_pop_index_0_removes_first():
    """Test pop(0) removes and returns first element."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    val = sl.pop(0)
    assert val == 'a'
    assert sl == ['b', 'c', 'd', 'e']

def test_pop_index_1_removes_second():
    """Test pop(1) removes and returns second element."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    val = sl.pop(1)
    assert val == 'b'
    assert sl == ['a', 'c', 'd', 'e']

def test_pop_negative_index_1_removes_last():
    """Test pop(-1) removes and returns last element."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    val = sl.pop(-1)
    assert val == 'e'
    assert sl == ['a', 'b', 'c', 'd']

def test_pop_negative_index_2_removes_second_to_last():
    """Test pop(-2) removes and returns second to last element."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    val = sl.pop(-2)
    assert val == 'd'
    assert sl == ['a', 'b', 'c', 'e']

def test_pop_single_element():
    """Test pop on single element list."""
    sl = SortedList(['a'])
    val = sl.pop()
    assert val == 'a'
    assert sl == []

def test_pop_multiple_operations():
    """Test multiple pop operations in sequence."""
    sl = SortedList(['e', 'a', 'c', 'd', 'b'])
    assert sl.pop() == 'e'
    assert sl == ['a', 'b', 'c', 'd']
    assert sl.pop(0) == 'a'
    assert sl == ['b', 'c', 'd']
    assert sl.pop(-1) == 'd'
    assert sl == ['b', 'c']

def test_pop_with_duplicates():
    """Test pop with duplicate values in list."""
    sl = SortedList([1, 2, 2, 3])
    assert sl.pop() == 3
    assert sl == [1, 2, 2]
    assert sl.pop(1) == 2
    assert sl == [1, 2]
