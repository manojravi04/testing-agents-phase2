import pytest
from sortedcontainers import SortedList

def test_contains_value_in_list():
    """Test __contains__ with value present in sorted list."""
    sl = SortedList([1, 2, 3, 4, 5])
    assert 3 in sl
    assert 1 in sl
    assert 5 in sl

def test_contains_value_not_in_list():
    """Test __contains__ with value not present in sorted list."""
    sl = SortedList([1, 2, 3, 4, 5])
    assert 0 not in sl
    assert 6 not in sl
    assert 2.5 not in sl
