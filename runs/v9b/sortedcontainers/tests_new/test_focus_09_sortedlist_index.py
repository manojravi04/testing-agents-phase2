"""Tests for SortedList.index focusing on unchecked lines from mutation analysis."""
from sortedcontainers import SortedList
import pytest

def test_index_stop_boundary_zero():
    """Test stop=0 boundary."""
    sl = SortedList('abcde')
    with pytest.raises(ValueError):
        sl.index('a', start=0, stop=0)

def test_index_value_not_in_list():
    """Test ValueError when value is not present (basic case)."""
    sl = SortedList('abcde')
    with pytest.raises(ValueError) as exc_info:
        sl.index('z')
    assert 'z' in str(exc_info.value)

def test_index_value_outside_range():
    """Test ValueError when value exists but outside start/stop range."""
    sl = SortedList('abcde')
    with pytest.raises(ValueError):
        sl.index('a', start=1)

def test_index_duplicate_values():
    """Test index returns first occurrence of duplicate value."""
    sl = SortedList([1, 2, 2, 3])
    assert sl.index(2) == 1

def test_index_with_key():
    """Test index with custom key function."""
    sl = SortedList([3, 1, 2], key=lambda x: -x)
    assert sl.index(2) == 1

def test_index_start_past_value():
    """Test start parameter past the value's position."""
    sl = SortedList('abcde')
    with pytest.raises(ValueError):
        sl.index('a', start=2)

def test_index_stop_before_value():
    """Test stop parameter before the value's position."""
    sl = SortedList('abcde')
    with pytest.raises(ValueError):
        sl.index('d', stop=2)
