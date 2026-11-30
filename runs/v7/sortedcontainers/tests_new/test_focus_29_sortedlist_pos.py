from sortedcontainers import SortedList
import pytest

def test_empty_list_access():
    """Test accessing empty list (boundary case for all lines)."""
    sl = SortedList()
    with pytest.raises(IndexError):
        sl[0]
    with pytest.raises(IndexError):
        sl[-1]

def test_single_element_list():
    """Test single element list (boundary for tree traversal)."""
    sl = SortedList([42])
    assert sl[0] == 42
    with pytest.raises(IndexError):
        sl[1]
    assert sl[-1] == 42
    with pytest.raises(IndexError):
        sl[-2]

def test_large_list_negative_index():
    """Test negative index with larger list (exercises tree traversal)."""
    sl = SortedList(range(100))
    assert sl[-1] == 99
    assert sl[-50] == 50
    with pytest.raises(IndexError):
        sl[-101]
