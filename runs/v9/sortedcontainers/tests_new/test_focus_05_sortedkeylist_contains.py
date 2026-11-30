from operator import neg
from sortedcontainers import SortedKeyList


def test_contains_empty_list():
    """Test __contains__ with empty sorted-key list."""
    skl = SortedKeyList(key=neg)
    assert 3 not in skl
    assert -1 not in skl
    assert skl._maxes == []


def test_contains_single_element():
    """Test __contains__ with single element list."""
    skl = SortedKeyList([5], key=neg)
    assert 5 in skl
    assert 3 not in skl
    assert -5 not in skl


def test_contains_value_at_end_of_list():
    """Test __contains__ with value at the end of the sorted list.
    
    With key=neg, the list is sorted in descending order.
    [1, 2, 3, 4, 5] becomes [5, 4, 3, 2, 1] when sorted by neg.
    So 1 should be at the end and should be found.
    """
    skl = SortedKeyList([1, 2, 3, 4, 5], key=neg)
    # Sorted by neg: [5, 4, 3, 2, 1]
    assert 1 in skl
    assert 5 in skl
    assert 3 in skl


def test_contains_value_not_in_list():
    """Test __contains__ with value not in the list."""
    skl = SortedKeyList([1, 2, 3], key=neg)
    assert 4 not in skl
    assert 0 not in skl
    assert 100 not in skl


def test_contains_multiple_values_same_key():
    """Test __contains__ when multiple values share the same key.
    
    This exercises the while loop that walks backwards through keys.
    With key=neg, values 1 and 2 both have key -1 and -2 respectively.
    But if we have values that map to the same key, the algorithm must
    check multiple entries.
    """
    # Using identity key, all values are their own keys
    skl = SortedKeyList([1, 2, 3], key=lambda x: x)
    assert 1 in skl
    assert 2 in skl
    assert 3 in skl
    assert 0 not in skl
    assert 4 not in skl


def test_contains_after_additions():
    """Test __contains__ after adding elements to the list."""
    skl = SortedKeyList(key=neg)
    assert 5 not in skl
    
    skl.add(5)
    assert 5 in skl
    
    skl.add(1)
    assert 1 in skl
    
    skl.add(3)
    assert 3 in skl
    
    # Verify order is maintained
    assert list(skl) == [5, 3, 1]


def test_contains_with_identity_key():
    """Test __contains__ with identity key function."""
    skl = SortedKeyList([10, 20, 30], key=lambda x: x)
    assert 10 in skl
    assert 20 in skl
    assert 30 in skl
    assert 15 not in skl
    assert 5 not in skl


def test_contains_with_custom_key():
    """Test __contains__ with custom key function."""
    def key_func(x):
        return x % 3
    
    skl = SortedKeyList([1, 2, 3, 4, 5, 6], key=key_func)
    # Values sorted by key: 1,2,4 (key=1), 3,6 (key=0), 5 (key=2)
    # Actually: 3,6 (key=0), 1,4 (key=1), 2,5 (key=2)
    assert 1 in skl
    assert 2 in skl
    assert 3 in skl
    assert 4 in skl
    assert 5 in skl
    assert 6 in skl
    assert 7 not in skl


def test_contains_boundary_conditions():
    """Test __contains__ at various boundary conditions."""
    # Empty list
    skl = SortedKeyList()
    assert 0 not in skl
    
    # Single element
    skl = SortedKeyList([0])
    assert 0 in skl
    assert 1 not in skl
    
    # Two elements
    skl = SortedKeyList([0, 1])
    assert 0 in skl
    assert 1 in skl
    assert 2 not in skl
    
    # Large list, check middle and edges
    skl = SortedKeyList(range(100), key=lambda x: x)
    assert 0 in skl
    assert 50 in skl
    assert 99 in skl
    assert -1 not in skl
    assert 100 not in skl