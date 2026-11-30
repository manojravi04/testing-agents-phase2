from operator import neg
from sortedcontainers import SortedKeyList

def test_discard_non_member_empty():
    """Discard from empty list should do nothing."""
    skl = SortedKeyList()
    skl.discard(1)
    assert len(skl) == 0

def test_discard_non_member_not_empty():
    """Discard non-existent value from non-empty list should do nothing."""
    skl = SortedKeyList([1, 2, 3])
    skl.discard(5)
    assert skl == [1, 2, 3]

def test_discard_member():
    """Discard existing member should remove it."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    skl.discard(3)
    assert skl == [1, 2, 4, 5]

def test_discard_multiple_members():
    """Discard multiple members one at a time."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    skl.discard(2)
    assert skl == [1, 3, 4, 5]
    skl.discard(4)
    assert skl == [1, 3, 5]

def test_discard_with_key_function():
    """Discard with key function as documented in docstring."""
    skl = SortedKeyList([5, 4, 3, 2, 1], key=neg)
    skl.discard(1)
    skl.discard(0)
    assert skl == [5, 4, 3, 2]

def test_discard_duplicate_values():
    """Discard one of duplicate values."""
    skl = SortedKeyList([1, 1, 2, 3], key=lambda x: x)
    skl.discard(1)
    assert skl == [1, 2, 3]

def test_discard_with_empty_sublist_boundary():
    """Discard when value is at boundary of sublists."""
    skl = SortedKeyList([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    skl.discard(5)
    assert skl == [1, 2, 3, 4, 6, 7, 8, 9, 10]

def test_discard_last_element():
    """Discard the last element in the list."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    skl.discard(5)
    assert skl == [1, 2, 3, 4]

def test_discard_first_element():
    """Discard the first element in the list."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    skl.discard(1)
    assert skl == [2, 3, 4, 5]

def test_discard_middle_element():
    """Discard an element in the middle of the list."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    skl.discard(3)
    assert skl == [1, 2, 4, 5]

def test_discard_with_string_key():
    """Discard with string key function."""
    skl = SortedKeyList(['banana', 'apple', 'cherry'], key=str.lower)
    skl.discard('apple')
    assert skl == ['banana', 'cherry']
