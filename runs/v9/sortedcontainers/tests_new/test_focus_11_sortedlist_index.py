"""Tests for SortedList.index focusing on unchecked lines and boundary values."""
import pytest
from sortedcontainers import SortedList

def test_index_negative_start_boundary():
    """Test negative start index at various values."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    result = sl.index('a', start=-1)
    assert result == 0
    result = sl.index('a', start=0)
    assert result == 0
    result = sl.index('b', start=1)
    assert result == 1

def test_index_negative_stop_exercises_stop_conversion():
    """Test negative stop index - exercises stop -= _len."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    with pytest.raises(ValueError, match='is not in list'):
        sl.index('a', stop=-1)

def test_index_start_stop_boundary_zero():
    """Test start and stop at 0."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    with pytest.raises(ValueError, match='is not in list'):
        sl.index('a', start=0, stop=0)
    result = sl.index('a', start=0, stop=1)
    assert result == 0
    result = sl.index('b', start=0, stop=1)
    assert result == 1

def test_index_negative_stop_boundary():
    """Test stop at -1, 0, 1."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    with pytest.raises(ValueError, match='is not in list'):
        sl.index('a', stop=-1)
    with pytest.raises(ValueError, match='is not in list'):
        sl.index('a', stop=0)
    result = sl.index('a', stop=1)
    assert result == 0

def test_index_value_not_in_list():
    """Test value not in list raises ValueError."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    with pytest.raises(ValueError, match='is not in list'):
        sl.index('z')

def test_index_empty_list():
    """Test index on empty list raises ValueError."""
    sl = SortedList()
    with pytest.raises(ValueError, match='is not in list'):
        sl.index('a')
