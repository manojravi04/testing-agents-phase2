from operator import neg
from sortedcontainers import SortedKeyList
import pytest


def test_remove_existing_element():
    """Test removing an element that exists in the sorted-key list."""
    skl = SortedKeyList([1, 2, 3, 4, 5], key=neg)
    # With key=neg, values are ordered: 5, 4, 3, 2, 1
    skl.remove(5)
    # After removing 5, should be [4, 3, 2, 1]
    assert skl == [4, 3, 2, 1]


def test_remove_empty_list():
    """Test removing from an empty list raises ValueError."""
    skl = SortedKeyList([], key=neg)
    with pytest.raises(ValueError, match="1 not in list"):
        skl.remove(1)


def test_remove_nonexistent_value():
    """Test removing a value not in the list raises ValueError."""
    skl = SortedKeyList([1, 2, 3], key=neg)
    # 0 is not in the list
    with pytest.raises(ValueError, match="0 not in list"):
        skl.remove(0)


def test_remove_duplicate_values():
    """Test removing one occurrence of a duplicate value."""
    skl = SortedKeyList([1, 2, 1, 3, 1], key=neg)
    # With key=neg, order is: 3, 2, 1, 1, 1
    skl.remove(1)
    # Should remove one 1, leaving [3, 2, 1, 1]
    assert skl == [3, 2, 1, 1]


def test_remove_first_element():
    """Test removing the first element in the sorted order."""
    skl = SortedKeyList([1, 2, 3, 4], key=neg)
    # First element (largest by neg key) is 4
    skl.remove(4)
    # After removal: [3, 2, 1]
    assert skl == [3, 2, 1]


def test_remove_last_element():
    """Test removing the last element in the sorted order."""
    skl = SortedKeyList([1, 2, 3, 4], key=neg)
    # Last element (smallest by neg key) is 1
    skl.remove(1)
    # After removal: [4, 3, 2]
    assert skl == [4, 3, 2]


def test_remove_single_element_list():
    """Test removing the only element from a single-element list."""
    skl = SortedKeyList([42], key=neg)
    skl.remove(42)
    assert skl == []


def test_remove_with_multiple_sublists():
    """Test removing element that requires traversing multiple sublists."""
    skl = SortedKeyList(range(10), key=neg)
    # With key=neg, order is: 9, 8, 7, 6, 5, 4, 3, 2, 1, 0
    # Remove element 5 (middle value)
    skl.remove(5)
    # After removal: [9, 8, 7, 6, 4, 3, 2, 1, 0]
    assert skl == [9, 8, 7, 6, 4, 3, 2, 1, 0]