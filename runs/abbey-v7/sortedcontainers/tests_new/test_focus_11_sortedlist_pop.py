from sortedcontainers import SortedList
import pytest

def test_pop_index_out_of_range_positive():
    """Test pop with positive index out of range raises IndexError."""
    sl = SortedList(['a', 'b', 'c'])
    with pytest.raises(IndexError):
        sl.pop(5)

def test_pop_multiple_operations():
    """Test multiple pop operations maintain sorted order."""
    sl = SortedList(['e', 'a', 'c', 'd', 'b'])
    assert list(sl) == ['a', 'b', 'c', 'd', 'e']
    val1 = sl.pop()
    assert val1 == 'e'
    assert list(sl) == ['a', 'b', 'c', 'd']
    val2 = sl.pop(0)
    assert val2 == 'a'
    assert list(sl) == ['b', 'c', 'd']
    val3 = sl.pop(-1)
    assert val3 == 'd'
    assert list(sl) == ['b', 'c']
    val4 = sl.pop(1)
    assert val4 == 'c'
    assert list(sl) == ['b']

def test_pop_with_duplicates():
    """Test pop with duplicate values."""
    sl = SortedList([1, 1, 1, 2, 2])
    val1 = sl.pop()
    assert val1 == 2
    assert list(sl) == [1, 1, 1, 2]
    val2 = sl.pop(0)
    assert val2 == 1
    assert list(sl) == [1, 1, 2]

def test_pop_single_element():
    """Test pop on single element list."""
    sl = SortedList(['x'])
    val = sl.pop()
    assert val == 'x'
    assert list(sl) == []
    with pytest.raises(IndexError):
        sl.pop()
