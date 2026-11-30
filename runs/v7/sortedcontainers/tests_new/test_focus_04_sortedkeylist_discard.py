from operator import neg
from sortedcontainers import SortedKeyList

def test_discard_nonexistent_value():
    """Test discard when value is not in the list."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    skl.discard(10)
    assert list(skl) == [1, 2, 3, 4, 5]

def test_discard_existing_value():
    """Test discard when value exists in the list."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    skl.discard(3)
    assert list(skl) == [1, 2, 4, 5]

def test_discard_empty_list():
    """Test discard on empty list."""
    skl = SortedKeyList()
    skl.discard(1)
    assert list(skl) == []

def test_discard_single_element():
    """Test discard from single element list."""
    skl = SortedKeyList([42])
    skl.discard(42)
    assert list(skl) == []

def test_discard_multiple_values():
    """Test discard multiple values from list."""
    skl = SortedKeyList([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    skl.discard(3)
    skl.discard(7)
    skl.discard(1)
    assert list(skl) == [2, 4, 5, 6, 8, 9, 10]

def test_discard_with_custom_key():
    """Test discard with modulo key function."""

    def modulo(x):
        return x % 3
    skl = SortedKeyList([1, 2, 3, 4, 5, 6, 7, 8, 9], key=modulo)
    skl.discard(6)
    assert list(skl) == [3, 9, 1, 4, 7, 2, 5, 8]

def test_discard_same_value_multiple_times():
    """Test discard same value multiple times (should be idempotent)."""
    skl = SortedKeyList([1, 2, 3])
    skl.discard(2)
    skl.discard(2)
    assert list(skl) == [1, 3]
