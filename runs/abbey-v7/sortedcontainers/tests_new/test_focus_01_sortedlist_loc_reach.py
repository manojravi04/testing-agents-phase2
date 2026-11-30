import pytest
from sortedcontainers import SortedList

def test_loc_small_list_minimal_traversal():
    """Test with small list - minimal tree traversal."""
    sl = SortedList([5, 10, 15])
    assert sl[0] == 5
    assert sl[1] == 10
    assert sl[2] == 15
