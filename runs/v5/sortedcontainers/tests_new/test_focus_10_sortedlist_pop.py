import pytest
from sortedcontainers import SortedList

def test_pop_default_index():
    """Test pop() with default index -1 (last element)."""
    sl = SortedList(['a', 'b', 'c'])
    result = sl.pop()
    assert result == 'c'
    assert sl == ['a', 'b']

def test_pop_empty_list():
    """Test pop() on empty list raises IndexError."""
    sl = SortedList()
    with pytest.raises(IndexError):
        sl.pop()

def test_pop_index_out_of_range():
    """Test pop(100) on small list raises IndexError."""
    sl = SortedList(['a', 'b'])
    with pytest.raises(IndexError):
        sl.pop(100)

def test_pop_negative_out_of_range():
    """Test pop(-100) on small list raises IndexError."""
    sl = SortedList(['a', 'b'])
    with pytest.raises(IndexError):
        sl.pop(-100)

def test_pop_multiple_operations():
    """Test multiple pop operations in sequence."""
    sl = SortedList(['z', 'a', 'm', 'b'])
    assert sl.pop() == 'z'
    assert sl == ['a', 'b', 'm']
    assert sl.pop(0) == 'a'
    assert sl == ['b', 'm']
    assert sl.pop(-1) == 'm'
    assert sl == ['b']
    assert sl.pop() == 'b'
    assert sl == []
