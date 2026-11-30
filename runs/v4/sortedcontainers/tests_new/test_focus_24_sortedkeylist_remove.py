import pytest
from operator import neg
from sortedcontainers import SortedKeyList

def test_remove_first_element():
    """Test removing the first element in the sorted order."""
    skl = SortedKeyList([1, 2, 3, 4, 5], key=neg)
    skl.remove(5)
    assert list(skl) == [4, 3, 2, 1]

def test_remove_last_element():
    """Test removing the last element in the sorted order."""
    skl = SortedKeyList([1, 2, 3, 4, 5], key=neg)
    skl.remove(1)
    assert list(skl) == [5, 4, 3, 2]

def test_remove_value_not_in_list():
    """Test that removing a non-existent value raises ValueError."""
    skl = SortedKeyList([1, 2, 3], key=neg)
    with pytest.raises(ValueError):
        skl.remove(0)

def test_remove_from_empty_list():
    """Test that removing from an empty list raises ValueError."""
    skl = SortedKeyList([], key=neg)
    with pytest.raises(ValueError):
        skl.remove(1)

def test_remove_multiple_times():
    """Test removing multiple elements from the same list."""
    skl = SortedKeyList([1, 2, 3, 4, 5], key=neg)
    skl.remove(5)
    skl.remove(3)
    assert list(skl) == [4, 2, 1]
