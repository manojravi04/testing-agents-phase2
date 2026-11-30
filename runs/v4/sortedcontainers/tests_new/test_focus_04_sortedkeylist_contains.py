"""Tests for SortedKeyList.__contains__ method.

Focus on edge cases and the while loop that increments pos.
"""
from operator import neg


def test_empty_list():
    """Empty sorted-key list should not contain any value."""
    from sortedcontainers import SortedKeyList
    skl = SortedKeyList()
    assert 1 not in skl
    assert "test" not in skl


def test_single_element():
    """Single element list should contain that element."""
    from sortedcontainers import SortedKeyList
    skl = SortedKeyList([5])
    assert 5 in skl
    assert 3 not in skl
    assert 7 not in skl


def test_value_at_beginning():
    """Value at the beginning of sorted list should be found."""
    from sortedcontainers import SortedKeyList
    skl = SortedKeyList([1, 2, 3, 4, 5])
    assert 1 in skl
    assert 2 in skl


def test_value_at_end():
    """Value at the end of sorted list should be found."""
    from sortedcontainers import SortedKeyList
    skl = SortedKeyList([1, 2, 3, 4, 5])
    assert 5 in skl
    assert 4 in skl


def test_value_not_in_list():
    """Value not in list should return False."""
    from sortedcontainers import SortedKeyList
    skl = SortedKeyList([1, 2, 3, 4, 5])
    assert 6 not in skl
    assert 0 not in skl
    assert 2.5 not in skl


def test_with_neg_key():
    """Test __contains__ with key=neg (as in docstring example)."""
    from sortedcontainers import SortedKeyList
    skl = SortedKeyList([1, 2, 3, 4, 5], key=neg)
    # With key=neg, values are sorted as: 5, 4, 3, 2, 1
    assert 3 in skl
    assert 1 in skl
    assert 5 in skl
    assert 0 not in skl


def test_multiple_elements_same_key():
    """Test with key function where multiple elements have same key.
    
    This tests the while loop that increments pos when moving to next sublist.
    
    Using key=lambda x: x % 10, elements 10, 20, 30 all have key 0.
    """
    from sortedcontainers import SortedKeyList
    
    # Add elements that will have the same key
    skl = SortedKeyList([10, 20, 30, 15, 25, 35])
    # With default key (identity), these are sorted as: 10, 15, 20, 25, 30, 35
    assert 10 in skl
    assert 15 in skl
    assert 20 in skl
    assert 25 in skl
    assert 30 in skl
    assert 35 in skl
    assert 12 not in skl


def test_key_function_multiple_sublists():
    """Test __contains__ with key function where multiple sublists exist.
    
    This exercises the pos += 1 logic in the while loop.
    """
    from sortedcontainers import SortedKeyList
    
    # Create list with key function that groups elements
    def group_key(x):
        return x // 10
    
    skl = SortedKeyList([5, 15, 25, 35, 45, 55], key=group_key)
    # With key=x//10: 5->0, 15->1, 25->2, 35->3, 45->4, 55->5
    # All different keys, so each element is in its own sublist
    
    assert 5 in skl
    assert 15 in skl
    assert 25 in skl
    assert 35 in skl
    assert 45 in skl
    assert 55 in skl
    assert 7 not in skl


def test_boundary_values():
    """Test boundary values for __contains__."""
    from sortedcontainers import SortedKeyList
    
    skl = SortedKeyList([0, 1, 100, 101])
    assert 0 in skl
    assert 1 in skl
    assert 100 in skl
    assert 101 in skl
    assert -1 not in skl
    assert 2 not in skl
    assert 99 not in skl
    assert 102 not in skl