from operator import neg
from sortedcontainers import SortedKeyList

def test_remove_with_key_function():
    """Test remove with a key function (neg)."""
    skl = SortedKeyList([1, 2, 3, 4, 5], key=neg)
    skl.remove(5)
    assert list(skl) == [4, 3, 2, 1]

def test_remove_multiple_times_same_key():
    """Test removing multiple items with same key."""
    skl = SortedKeyList([1, 1, 1, 2, 2])
    skl.remove(1)
    assert list(skl) == [1, 1, 2, 2]
    skl.remove(1)
    assert list(skl) == [1, 2, 2]
    skl.remove(1)
    assert list(skl) == [2, 2]

def test_remove_all_same_key_values():
    """Test removing all values that share the same key."""
    skl = SortedKeyList([5, 5, 5], key=neg)
    skl.remove(5)
    assert list(skl) == [5, 5]
    skl.remove(5)
    assert list(skl) == [5]
    skl.remove(5)
    assert list(skl) == []

def test_remove_with_duplicates_and_key_function():
    """Test removing from list with duplicates and key function."""
    skl = SortedKeyList([10, 20, 10, 30, 20], key=neg)
    skl.remove(30)
    assert list(skl) == [20, 20, 10, 10]
    skl.remove(20)
    assert list(skl) == [20, 10, 10]
    skl.remove(10)
    assert list(skl) == [20, 10]

def test_remove_last_element():
    """Test removing the last element from the list."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    skl.remove(5)
    assert list(skl) == [1, 2, 3, 4]

def test_remove_from_last_sublist():
    """Test removing value from the last sublist."""
    skl = SortedKeyList([1, 2, 3, 1, 2, 3], key=lambda x: x % 3)
    skl.remove(2)
    assert list(skl) == [3, 3, 1, 1, 2]
