from sortedcontainers import SortedList
import pytest

def test_index_negative_start_boundary():
    """Test negative start index -1 is converted correctly."""
    sl = SortedList('abcde')
    assert sl.index('e', start=-1) == 4

def test_index_negative_start_zero():
    """Test negative start index 0 works like positive 0."""
    sl = SortedList('abcde')
    assert sl.index('a', start=0) == 0

def test_index_stop_one():
    """Test stop=1 limits search to first element."""
    sl = SortedList('abcde')
    assert sl.index('a', stop=1) == 0

def test_index_stop_negative():
    """Test negative stop index is converted correctly."""
    sl = SortedList('abcde')
    assert sl.index('d', stop=-1) == 3

def test_index_value_at_boundary():
    """Test value at exact boundary of start and stop."""
    sl = SortedList('abcde')
    assert sl.index('b', start=1) == 1

def test_index_multiple_occurrences():
    """Test index returns first occurrence within range."""
    sl = SortedList('aabbcc')
    assert sl.index('a', start=0, stop=3) == 0
