from sortedcontainers import SortedList
import pytest

def test_index_value_not_in_list():
    """Test ValueError when value is not in list - docstring spec."""
    sl = SortedList('abcde')
    with pytest.raises(ValueError) as excinfo:
        sl.index('z')
    assert 'z' in str(excinfo.value)

def test_index_empty_list():
    """Test ValueError for empty list - docstring spec."""
    sl = SortedList()
    with pytest.raises(ValueError):
        sl.index('a')

def test_index_start_stop_range():
    """Test that value must be within start/stop range - docstring spec."""
    sl = SortedList('abcde')
    with pytest.raises(ValueError):
        sl.index('c', start=0, stop=1)
    with pytest.raises(ValueError):
        sl.index('c', start=3, stop=5)
    result = sl.index('c', start=0, stop=3)
    assert result == 2

def test_index_duplicate_values():
    """Test index with duplicate values - returns first occurrence."""
    sl = SortedList([1, 2, 2, 3])
    result = sl.index(2)
    assert result == 1
    result = sl.index(2, start=0, stop=2)
    assert result == 1
    result = sl.index(2, start=2, stop=4)
    assert result == 2

def test_index_negative_start_stop_combination():
    """Test negative start and stop together - exercises lines 1415, 1416, 1421."""
    sl = SortedList('abcde')
    result = sl.index('a', start=-1, stop=-1)
    assert result == 0
