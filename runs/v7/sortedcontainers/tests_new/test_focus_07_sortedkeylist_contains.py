from sortedcontainers import SortedKeyList
from operator import neg


def test_contains_empty_list():
    """Test that empty SortedKeyList returns False for any value."""
    skl = SortedKeyList(key=neg)
    assert 5 not in skl
    assert -10 not in skl
    assert 0 not in skl


def test_contains_value_not_in_list():
    """Test that value not in list returns False."""
    skl = SortedKeyList([1, 2, 3, 4, 5], key=neg)
    assert 10 not in skl
    assert 0 not in skl
    assert -100 not in skl


def test_contains_value_at_end_of_list():
    """Test that value at end of list (after bisect) returns False."""
    # With key=neg, list [1,2,3,4,5] becomes sorted as [5,4,3,2,1]
    # _maxes will have the negated keys
    skl = SortedKeyList([1, 2, 3, 4, 5], key=neg)
    # 5 is at the end, neg(5) = -5, which is the smallest
    assert 5 in skl
    # 6 would be after all elements
    assert 6 not in skl


def test_contains_value_in_middle():
    """Test that value in middle of list returns True."""
    skl = SortedKeyList([1, 2, 3, 4, 5], key=neg)
    assert 3 in skl
    assert 2 in skl
    assert 4 in skl


def test_contains_with_duplicate_keys():
    """Test that value with duplicate key is found."""
    # All values have different keys with neg, but test the logic
    # when multiple values map to same key
    skl = SortedKeyList([1, 2, 3, 4, 5], key=lambda x: x % 2)
    # 1 and 3 both have key 1, 2 and 4 have key 0
    assert 1 in skl
    assert 3 in skl
    assert 2 in skl
    assert 4 in skl


def test_contains_all_values_in_list():
    """Test that all values in list are found."""
    skl = SortedKeyList([1, 2, 3, 4, 5], key=neg)
    for val in [1, 2, 3, 4, 5]:
        assert val in skl


def test_contains_single_element_list():
    """Test contains with single element list."""
    skl = SortedKeyList([42], key=neg)
    assert 42 in skl
    assert 41 not in skl
    assert 43 not in skl


def test_contains_after_multiple_operations():
    """Test contains after adding and removing elements."""
    skl = SortedKeyList([1, 2, 3, 4, 5], key=neg)
    assert 3 in skl
    
    # Remove some elements
    skl.remove(1)
    assert 1 not in skl
    assert 3 in skl
    
    # Add new element
    skl.add(10)
    assert 10 in skl
    assert 3 in skl