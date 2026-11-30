import pytest
from sortedcontainers import SortedList

def test_count_after_clear():
    """Test count after clearing the list."""
    sl = SortedList([1, 2, 2, 3, 3, 3])
    sl.clear()
    assert sl.count(1) == 0
    assert sl.count(2) == 0
    assert sl.count(3) == 0
    assert len(sl) == 0
