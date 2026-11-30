import pytest
from sortedcontainers import SortedList

def test_index_stop_one_runs_line_1421():
    """Test stop=1 boundary."""
    sl = SortedList('abcde')
    assert sl.index('a', stop=1) == 0

def test_index_value_in_middle_range():
    """Test value found in middle of start/stop range."""
    sl = SortedList('abcde')
    assert sl.index('c', start=1, stop=4) == 2

def test_index_value_at_start_boundary():
    """Test value at start boundary."""
    sl = SortedList('abcde')
    assert sl.index('b', start=1, stop=5) == 1

def test_index_negative_start_and_stop():
    """Test both start and stop as negative indices."""
    sl = SortedList('abcde')
    assert sl.index('d', start=-2, stop=-1) == 3
