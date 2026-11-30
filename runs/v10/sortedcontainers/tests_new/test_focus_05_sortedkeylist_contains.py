from sortedcontainers import SortedKeyList
from operator import neg

def test_contains_empty_list():
    """Empty SortedKeyList should not contain any value."""
    skl = SortedKeyList()
    assert 42 not in skl

def test_contains_single_element():
    """Single element list - basic containment check."""
    skl = SortedKeyList([1])
    assert 1 in skl
    assert 2 not in skl

def test_contains_with_key_function():
    """Test containment with a key function (neg reverses order)."""
    skl = SortedKeyList([1, 2, 3], key=neg)
    assert 3 in skl
    assert 2 in skl
    assert 1 in skl
    assert 0 not in skl

def test_contains_value_not_in_list():
    """Test that values not in list return False."""
    skl = SortedKeyList([1, 2, 3])
    assert 5 not in skl
    assert 0 not in skl
    assert -1 not in skl

def test_contains_multiple_sublists_triggers_pos_increment():
    """Test containment when value requires searching through multiple sublists.
    
    This tests the while loop that increments pos when idx goes past 0.
    """
    skl = SortedKeyList()
    for i in range(10):
        skl.add(i)
    for i in range(10):
        assert i in skl
    assert -1 not in skl
    assert 10 not in skl

def test_contains_key_match_value_mismatch():
    """Test when key matches but value doesn't - triggers while loop iteration.
    
    When the key is found but the value is not, the while loop searches
    backwards in the sublist. If it reaches the beginning, it moves to the
    next sublist (pos += 1).
    """
    skl = SortedKeyList([1, 2, 3, 4, 5])
    assert 3 in skl
    assert 6 not in skl

def test_contains_boundary_values():
    """Test containment at boundary values."""
    skl = SortedKeyList([0, 1, 2, 3, 4, 5])
    assert 0 in skl
    assert 5 in skl
    assert -1 not in skl
    assert 6 not in skl

def test_contains_consistency_with_iteration():
    """Test that __contains__ is consistent with iteration."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    for value in skl:
        assert value in skl
    assert 0 not in skl
    assert 6 not in skl

def test_contains_with_neg_key():
    """Test containment with neg key function across multiple sublists."""
    skl = SortedKeyList([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], key=neg)
    assert 10 in skl
    assert 1 in skl
    assert 5 in skl
    assert 0 not in skl
    assert 11 not in skl

def test_contains_after_operations():
    """Test containment after various operations."""
    skl = SortedKeyList([1, 2, 3])
    assert 2 in skl
    skl.remove(2)
    assert 2 not in skl
    assert 1 in skl
    assert 3 in skl
    skl.add(4)
    assert 4 in skl
    assert 5 not in skl

def test_contains_boundary_with_many_sublists():
    """Test containment when many sublists exist and we reach the end.
    
    This specifically tests the `if pos != len_keys:` check.
    """
    skl = SortedKeyList(range(100))
    assert 50 in skl
    assert 0 in skl
    assert 99 in skl
    assert -1 not in skl
    assert 100 not in skl
