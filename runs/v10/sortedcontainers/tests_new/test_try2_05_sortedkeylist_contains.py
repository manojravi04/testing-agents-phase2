from sortedcontainers import SortedKeyList
from operator import neg

def test_contains_value_with_key_beyond_last_sublist():
    """Test containment when key exists but value doesn't, requiring pos increment."""
    skl = SortedKeyList([1, 2, 3, 4, 5], key=lambda x: x % 3)
    assert 100 not in skl
    assert 101 not in skl

def test_contains_with_neg_key_reversed_order():
    """Test containment with neg key function that reverses order."""
    skl = SortedKeyList([1, 2, 3, 4, 5], key=neg)
    assert 1 in skl
    assert 2 in skl
    assert 3 in skl
    assert 4 in skl
    assert 5 in skl
    assert 0 not in skl
    assert 6 not in skl
    assert -1 not in skl

def test_contains_empty_after_clear():
    """Test containment after clearing the list."""
    skl = SortedKeyList([1, 2, 3, 4, 5], key=lambda x: x % 3)
    skl.clear()
    assert 1 not in skl
    assert 0 not in skl
    assert 100 not in skl

def test_contains_with_single_element_list():
    """Test containment with minimal list - single element."""
    skl = SortedKeyList([42], key=lambda x: x)
    assert 42 in skl
    assert 41 not in skl
    assert 43 not in skl

def test_contains_boundary_key_values():
    """Test containment at boundary key values."""
    skl = SortedKeyList([1, 2, 3, 4, 5], key=lambda x: x)
    assert 1 in skl
    assert 5 in skl
    assert 0 not in skl
    assert 6 not in skl
