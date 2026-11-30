from sortedcontainers import SortedList
import pytest

def test_index_negative_start_boundary():
    """Test start=0 and start=1 boundaries."""
    sl = SortedList('abcde')
    assert sl.index('a', start=0) == 0
    assert sl.index('b', start=1) == 1

def test_index_value_not_in_range():
    """Test ValueError when value not in [start, stop] range."""
    sl = SortedList('abcde')
    with pytest.raises(ValueError):
        sl.index('z')
    with pytest.raises(ValueError):
        sl.index('a', start=1)
    with pytest.raises(ValueError):
        sl.index('a', stop=0)

def test_index_empty_list():
    """Test index on empty list."""
    sl = SortedList()
    with pytest.raises(ValueError):
        sl.index('a')

def test_index_duplicate_values():
    """Test index with duplicate values."""
    sl = SortedList([1, 1, 1, 2])
    assert sl.index(1) == 0
    assert sl.index(1, start=1) == 1

def test_index_value_at_boundary():
    """Test value at exact boundary of range."""
    sl = SortedList('abcde')
    assert sl.index('a', start=0) == 0
    assert sl.index('a', stop=1) == 0
