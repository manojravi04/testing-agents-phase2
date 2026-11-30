from operator import neg
from sortedcontainers import SortedKeyList

def test_key_equal_to_maxes_bound():
    """Test value at boundary of key range."""
    skl = SortedKeyList([1, 2, 3, 4, 5], key=neg)
    assert 5 in skl
    assert 6 not in skl
    assert 0 not in skl

def test_value_in_list_with_key_function():
    """Test normal case where value exists in list with key function."""
    skl = SortedKeyList([1, 2, 3, 4, 5], key=neg)
    assert 3 in skl
    assert 1 in skl
    assert 5 in skl

def test_multiple_values_same_key():
    """Test that values with same key are all checked."""
    skl = SortedKeyList([1, 11, 21], key=lambda x: x % 10)
    assert 1 in skl
    assert 11 in skl
    assert 21 in skl
    assert 2 not in skl

def test_key_matches_but_value_not_present():
    """Test when key matches but actual value is not in list."""
    skl = SortedKeyList([11, 21, 31], key=lambda x: x % 10)
    assert 1 not in skl

def test_empty_iterable_initialization():
    """Test __contains__ on list initialized from empty iterable."""
    skl = SortedKeyList(iter([]))
    assert 1 not in skl

def test_single_element_list():
    """Test __contains__ with single element list."""
    skl = SortedKeyList([42])
    assert 42 in skl
    assert 41 not in skl
    assert 43 not in skl

def test_single_element_with_key():
    """Test __contains__ with single element and key function."""
    skl = SortedKeyList([42], key=neg)
    assert 42 in skl
    assert 41 not in skl
    assert 43 not in skl
