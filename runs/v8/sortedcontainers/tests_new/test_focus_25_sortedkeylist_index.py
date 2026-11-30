from operator import neg
import pytest
from sortedcontainers import SortedKeyList

def test_index_negative_start_boundary_one():
    """Test that start=1 is handled correctly (boundary value)."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    result = skl.index(2, start=1)
    assert result == 1

def test_index_negative_stop_boundary_zero():
    """Test that stop=0 is handled correctly (boundary value)."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    result = skl.index(1, stop=0)
    assert result == 0

def test_index_negative_stop_boundary_one():
    """Test that stop=1 is handled correctly (boundary value)."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    result = skl.index(1, stop=1)
    assert result == 0

def test_index_negative_indices_with_key_function():
    """Test negative indices work with key function (from docstring example)."""
    skl = SortedKeyList([5, 4, 3, 2, 1], key=neg)
    result = skl.index(2, start=-1, stop=-1)
    with pytest.raises(ValueError, match='2 is not in list'):
        skl.index(2, start=-1, stop=-1)

def test_index_value_at_boundary_of_search_range():
    """Test that value at exactly the boundary of start/stop is found."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    result = skl.index(3, start=0, stop=3)
    assert result == 2

def test_index_value_just_outside_search_range():
    """Test that value just outside the search range raises ValueError."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    with pytest.raises(ValueError, match='4 is not in list'):
        skl.index(4, start=0, stop=3)

def test_index_empty_list():
    """Test that empty list raises ValueError for any value."""
    skl = SortedKeyList()
    with pytest.raises(ValueError, match='is not in list'):
        skl.index(1)

def test_index_value_not_in_list():
    """Test that value not in list raises ValueError."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    with pytest.raises(ValueError, match='0 is not in list'):
        skl.index(0)
