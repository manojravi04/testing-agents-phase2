import pytest
from sortedcontainers import SortedKeyList

def test_discard_empty_list():
    """Test discard on empty list - should do nothing."""
    skl = SortedKeyList()
    skl.discard(42)
    assert len(skl) == 0
    assert skl == []

def test_discard_not_in_list():
    """Test discard value not in list - should do nothing."""
    skl = SortedKeyList([1, 2, 3])
    skl.discard(100)
    assert len(skl) == 3
    assert 100 not in skl
    assert skl == [1, 2, 3]

def test_discard_single_element():
    """Test discard from single element list."""
    skl = SortedKeyList([42])
    skl.discard(42)
    assert len(skl) == 0
    assert 42 not in skl
    assert skl == []

def test_discard_exact_boundary():
    """Test discard at various positions in sorted list."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    skl.discard(1)
    assert len(skl) == 4
    assert 1 not in skl
    assert skl == [2, 3, 4, 5]
    skl = SortedKeyList([1, 2, 3, 4, 5])
    skl.discard(3)
    assert len(skl) == 4
    assert 3 not in skl
    assert skl == [1, 2, 4, 5]
    skl = SortedKeyList([1, 2, 3, 4, 5])
    skl.discard(5)
    assert len(skl) == 4
    assert 5 not in skl
    assert skl == [1, 2, 3, 4]

def test_discard_with_key_function():
    """Test discard with key function as documented in docstring."""
    from operator import neg
    skl = SortedKeyList([5, 4, 3, 2, 1], key=neg)
    skl.discard(1)
    assert 1 not in skl
    assert len(skl) == 4
    assert skl == [5, 4, 3, 2]
    skl.discard(0)
    assert len(skl) == 4
    assert 0 not in skl

def test_discard_multiple_operations():
    """Test multiple discard operations in sequence."""
    skl = SortedKeyList([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    skl.discard(3)
    skl.discard(7)
    skl.discard(10)
    assert 3 not in skl
    assert 7 not in skl
    assert 10 not in skl
    assert len(skl) == 7
    assert skl == [1, 2, 4, 5, 6, 8, 9]

def test_discard_boundary_with_many_elements():
    """Test discard with larger list to exercise inner loop."""
    skl = SortedKeyList(list(range(100)))
    skl.discard(50)
    assert 50 not in skl
    assert len(skl) == 99
    skl.discard(0)
    skl.discard(99)
    assert 0 not in skl
    assert 99 not in skl
    assert len(skl) == 97
    expected = list(range(1, 50)) + list(range(51, 99))
    assert list(skl) == expected
