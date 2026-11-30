import pytest
from operator import neg
from sortedcontainers import SortedKeyList


def test_remove_single_element():
    """Test removing the only element from a sorted-key list."""
    slt = SortedKeyList([1])
    slt.remove(1)
    assert len(slt) == 0


def test_remove_from_empty_raises():
    """Test that removing from empty list raises ValueError."""
    slt = SortedKeyList()
    with pytest.raises(ValueError, match="not in list"):
        slt.remove(1)


def test_remove_value_not_in_list():
    """Test that removing a value not in list raises ValueError."""
    slt = SortedKeyList([1, 2, 3])
    with pytest.raises(ValueError, match="not in list"):
        slt.remove(0)


def test_remove_with_key_function():
    """Test remove with key function (as shown in docstring)."""
    skl = SortedKeyList([1, 2, 3, 4, 5], key=neg)
    skl.remove(5)
    assert list(skl) == [4, 3, 2, 1]


def test_remove_multiple_elements():
    """Test removing multiple elements from sorted-key list."""
    slt = SortedKeyList([1, 2, 3, 4, 5])
    slt.remove(3)
    assert list(slt) == [1, 2, 4, 5]
    slt.remove(1)
    assert list(slt) == [2, 4, 5]
    slt.remove(2)
    assert list(slt) == [4, 5]


def test_remove_all_duplicates():
    """Test removing all occurrences of a duplicate value."""
    slt = SortedKeyList([1, 1, 1, 1])
    slt.remove(1)
    assert len(slt) == 3


def test_remove_with_key_duplicates():
    """Test removing value when key function creates duplicates."""
    def key_func(x):
        return x % 3
    slt = SortedKeyList([1, 2, 3, 4, 5, 6], key=key_func)
    slt.remove(1)
    assert len(slt) == 5


def test_remove_first_and_last():
    """Test removing first and last elements."""
    slt = SortedKeyList([1, 2, 3, 4, 5])
    slt.remove(1)
    slt.remove(5)
    assert list(slt) == [2, 3, 4]


def test_remove_mixed_key_values():
    """Test remove with key function that has mixed values."""
    slt = SortedKeyList([1, 2, 3, 4, 5], key=neg)
    slt.remove(4)
    slt.remove(2)
    slt.remove(3)
    assert list(slt) == [5, 1]