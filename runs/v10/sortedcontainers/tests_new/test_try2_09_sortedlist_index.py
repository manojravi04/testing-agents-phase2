from sortedcontainers import SortedList
import pytest

def test_index_key_function():
    """Test index with key function - documented behavior."""
    sl = SortedList([3, 1, 2], key=lambda x: -x)
    assert sl.index(3) == 0
