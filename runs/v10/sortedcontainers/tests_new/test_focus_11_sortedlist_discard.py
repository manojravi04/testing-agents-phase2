import pytest
from sortedcontainers import SortedList

def test_discard_non_existing_value():
    """Test discard does nothing when value is not a member."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(10)
    assert list(sl) == [1, 2, 3, 4, 5]

def test_discard_empty_list():
    """Test discard on empty sorted list."""
    sl = SortedList()
    sl.discard(1)
    assert list(sl) == []
