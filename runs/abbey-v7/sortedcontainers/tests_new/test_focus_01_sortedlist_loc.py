import pytest
from sortedcontainers import SortedList

def test_loc_single_element():
    """Test with single element - minimal case."""
    sl = SortedList([42])
    assert sl[0] == 42
    assert len(sl) == 1

def test_loc_with_key_function():
    """Test _loc with key function - exercises index calculation."""

    def key_func(x):
        return x % 3
    sl = SortedList([1, 2, 3, 4, 5, 6, 7, 8, 9], key=key_func)
    assert sl[0] == 3
    assert sl[3] == 1
    assert sl[8] == 8

def test_loc_large_list():
    """Test with larger list to exercise full tree traversal."""
    sl = SortedList(range(100))
    assert sl[0] == 0
    assert sl[50] == 50
    assert sl[99] == 99
