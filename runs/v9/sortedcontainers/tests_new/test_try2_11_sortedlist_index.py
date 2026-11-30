"""Tests for SortedList.index focusing on unchecked lines and boundary values."""
import pytest
from sortedcontainers import SortedList

def test_index_with_duplicates():
    """Test index with duplicate values in list."""
    sl = SortedList([1, 2, 2, 3, 3, 3])
    assert sl.index(2) == 1
    assert sl.index(3) == 3

def test_index_after_add_operations():
    """Test index after adding values to the list."""
    sl = SortedList(['a', 'c', 'e'])
    sl.add('b')
    assert sl.index('b') == 1
    sl.add('d')
    assert sl.index('d') == 3

def test_index_with_start_stop_in_range():
    """Test index with valid start and stop range."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    result = sl.index('c', start=1, stop=4)
    assert result == 2
    result = sl.index('d', start=1, stop=4)
    assert result == 3

def test_index_start_out_of_range():
    """Test index when start is beyond value position."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    with pytest.raises(ValueError, match='is not in list'):
        sl.index('a', start=5)

def test_index_stop_out_of_range():
    """Test index when stop is before value position."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    with pytest.raises(ValueError, match='is not in list'):
        sl.index('d', stop=2)

def test_index_negative_start_stop_combination():
    """Test index with both negative start and stop."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    with pytest.raises(ValueError, match='is not in list'):
        sl.index('a', start=-1, stop=-1)

def test_index_boundary_at_list_end():
    """Test index with stop at list end."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    assert sl.index('e', stop=5) == 4
    assert sl.index('e', stop=6) == 4
    with pytest.raises(ValueError, match='is not in list'):
        sl.index('e', stop=4)

def test_index_after_remove_operations():
    """Test index after removing values from the list."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    sl.remove('b')
    assert sl.index('c') == 1
    assert sl.index('d') == 2

def test_index_with_start_at_value_position():
    """Test index when start equals the value's position."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    assert sl.index('c', start=2) == 2
    assert sl.index('d', start=3) == 3

def test_index_with_stop_at_value_position():
    """Test index when stop equals the value's position + 1."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    assert sl.index('c', stop=3) == 2
    assert sl.index('d', stop=4) == 3

def test_index_value_at_start_boundary():
    """Test index where value is exactly at start boundary."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    assert sl.index('b', start=1, stop=2) == 1
    assert sl.index('b', start=0, stop=2) == 1

def test_index_value_at_stop_boundary():
    """Test index where value is exactly at stop boundary."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    assert sl.index('d', start=2, stop=4) == 3
    assert sl.index('d', start=3, stop=5) == 3

def test_index_empty_list_with_start_stop():
    """Test index on empty list with start and stop parameters."""
    sl = SortedList()
    with pytest.raises(ValueError, match='is not in list'):
        sl.index('a', start=0, stop=0)
    with pytest.raises(ValueError, match='is not in list'):
        sl.index('a', start=-1, stop=-1)

def test_index_with_many_duplicates():
    """Test index with many duplicate values."""
    sl = SortedList([1, 1, 1, 1, 1, 1, 1, 1, 1, 1])
    assert sl.index(1) == 0
    assert sl.index(1, start=0) == 0
