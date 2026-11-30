from sortedcontainers import SortedList
import pytest

def test_pop_default_index():
    """Test pop() with default index=-1 (last element)."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    val = sl.pop()
    assert val == 'e'
    assert list(sl) == ['a', 'b', 'c', 'd']

def test_pop_index_0():
    """Test pop(0) - first element. This triggers the index==0 branch."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    val = sl.pop(0)
    assert val == 'a'
    assert list(sl) == ['b', 'c', 'd', 'e']

def test_pop_index_1():
    """Test pop(1) - second element. Triggers the middle branch."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    val = sl.pop(1)
    assert val == 'b'
    assert list(sl) == ['a', 'c', 'd', 'e']

def test_pop_index_2():
    """Test pop(2) - third element. Triggers the middle branch."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    val = sl.pop(2)
    assert val == 'c'
    assert list(sl) == ['a', 'b', 'd', 'e']

def test_pop_index_3():
    """Test pop(3) - fourth element. Triggers the middle branch."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    val = sl.pop(3)
    assert val == 'd'
    assert list(sl) == ['a', 'b', 'c', 'e']

def test_pop_index_4():
    """Test pop(4) - last element by positive index. Triggers index==len-1."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    val = sl.pop(4)
    assert val == 'e'
    assert list(sl) == ['a', 'b', 'c', 'd']

def test_pop_negative_index_1():
    """Test pop(-1) - last element. Triggers index==-1 branch."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    val = sl.pop(-1)
    assert val == 'e'
    assert list(sl) == ['a', 'b', 'c', 'd']

def test_pop_negative_index_2():
    """Test pop(-2) - second to last. Triggers negative index branch."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    val = sl.pop(-2)
    assert val == 'd'
    assert list(sl) == ['a', 'b', 'c', 'e']

def test_pop_negative_index_3():
    """Test pop(-3) - third to last. Triggers negative index branch."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    val = sl.pop(-3)
    assert val == 'c'
    assert list(sl) == ['a', 'b', 'd', 'e']

def test_pop_empty_raises():
    """Test pop() on empty list raises IndexError."""
    sl = SortedList()
    with pytest.raises(IndexError, match='pop index out of range'):
        sl.pop()

def test_pop_out_of_range():
    """Test pop(10) on small list raises IndexError."""
    sl = SortedList(['a', 'b', 'c'])
    with pytest.raises(IndexError):
        sl.pop(10)

def test_pop_out_of_range_negative():
    """Test pop(-10) on small list raises IndexError."""
    sl = SortedList(['a', 'b', 'c'])
    with pytest.raises(IndexError):
        sl.pop(-10)

def test_pop_single_element():
    """Test pop() on single element list."""
    sl = SortedList(['x'])
    val = sl.pop()
    assert val == 'x'
    assert list(sl) == []

def test_pop_with_duplicates():
    """Test pop() with duplicate values."""
    sl = SortedList(['a', 'a', 'a', 'b', 'b'])
    val = sl.pop()
    assert val == 'b'
    assert list(sl) == ['a', 'a', 'a', 'b']

def test_pop_index_middle():
    """Test pop(2) with multiple elements to hit unchecked lines."""
    sl = SortedList([1, 2, 3, 4, 5, 6, 7])
    val = sl.pop(2)
    assert val == 3
    assert list(sl) == [1, 2, 4, 5, 6, 7]

def test_pop_index_0_middle_list():
    """Test pop(0) on list with multiple elements."""
    sl = SortedList([10, 20, 30, 40, 50])
    val = sl.pop(0)
    assert val == 10
    assert list(sl) == [20, 30, 40, 50]

def test_pop_multiple_operations():
    """Test multiple pop operations in sequence."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    assert sl.pop() == 'e'
    assert sl.pop(0) == 'a'
    assert sl.pop(1) == 'b'
    assert sl.pop(-1) == 'd'
    assert list(sl) == ['c']
    assert sl.pop() == 'c'
    assert list(sl) == []
