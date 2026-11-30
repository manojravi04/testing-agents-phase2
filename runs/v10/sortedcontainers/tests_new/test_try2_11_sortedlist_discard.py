import pytest
from sortedcontainers import SortedList

def test_discard_value_not_in_list_after_operations():
    """Test discarding a value that was never added."""
    sl = SortedList([1, 2, 3])
    sl.discard(5)
    sl.discard(100)
    sl.discard(-1)
    assert list(sl) == [1, 2, 3]

def test_discard_empty_list_multiple_times():
    """Test discarding from empty list multiple times."""
    sl = SortedList()
    sl.discard(1)
    sl.discard(2)
    sl.discard(3)
    sl.discard(4)
    sl.discard(5)
    assert list(sl) == []
