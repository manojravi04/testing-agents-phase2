from sortedcontainers import SortedList
import pytest

def test_pop_empty_list():
    """Test that popping from empty list raises IndexError."""
    sl = SortedList()
    with pytest.raises(IndexError, match='pop index out of range'):
        sl.pop()

def test_pop_default_index_last_element():
    """Test that pop() without index removes last element (default index=-1)."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    val = sl.pop()
    assert val == 'e'
    assert sl == SortedList(['a', 'b', 'c', 'd'])

def test_pop_index_0_first_element():
    """Test that pop(0) removes first element in sorted list."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    val = sl.pop(0)
    assert val == 'a'
    assert sl == SortedList(['b', 'c', 'd', 'e'])

def test_pop_index_1_second_element():
    """Test that pop(1) removes second element in sorted list."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    val = sl.pop(1)
    assert val == 'b'
    assert sl == SortedList(['a', 'c', 'd', 'e'])

def test_pop_negative_index_1_last_element():
    """Test that pop(-1) removes last element."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    val = sl.pop(-1)
    assert val == 'e'
    assert sl == SortedList(['a', 'b', 'c', 'd'])

def test_pop_negative_index_2_second_last():
    """Test that pop(-2) removes second to last element."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    val = sl.pop(-2)
    assert val == 'd'
    assert sl == SortedList(['a', 'b', 'c', 'e'])

def test_pop_single_element_list():
    """Test that pop on single element list works correctly."""
    sl = SortedList(['a'])
    val = sl.pop()
    assert val == 'a'
    assert sl == SortedList([])

def test_pop_single_element_with_index_0():
    """Test that pop(0) on single element list works correctly."""
    sl = SortedList(['a'])
    val = sl.pop(0)
    assert val == 'a'
    assert sl == SortedList([])

def test_pop_preserves_sorted_order():
    """Test that pop maintains sorted order of remaining elements."""
    sl = SortedList([5, 1, 3, 2, 4])
    sl.pop()
    sl.pop()
    assert sl == SortedList([1, 2, 3])

def test_pop_multiple_times():
    """Test multiple pops in sequence."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    assert sl.pop() == 'e'
    assert sl.pop() == 'd'
    assert sl.pop(0) == 'a'
    assert sl == SortedList(['b', 'c'])

def test_pop_with_duplicates():
    """Test pop with duplicate values in sorted list."""
    sl = SortedList(['a', 'a', 'a', 'b', 'b'])
    val = sl.pop(0)
    assert val == 'a'
    assert sl == SortedList(['a', 'a', 'b', 'b'])
    val = sl.pop(-1)
    assert val == 'b'
    assert sl == SortedList(['a', 'a', 'b'])
