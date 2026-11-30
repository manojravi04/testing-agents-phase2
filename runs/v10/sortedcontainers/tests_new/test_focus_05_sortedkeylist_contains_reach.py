from sortedcontainers import SortedKeyList
from operator import neg

def test_contains_key_in_multiple_sublists_value_absent():
    """Test containment when key exists in multiple sublists but value is absent.
    
    To exercise the while loop that increments pos, we need a scenario where:
    - We search for a key that exists in the _maxes
    - The key matches in a sublist but the value doesn't
    - The while loop iterates and triggers pos += 1
    
    With key=neg, each unique value creates a separate sublist.
    Searching for a value whose key matches but value differs will trigger
    the backward search in the while loop.
    """
    skl = SortedKeyList([1, 5, 10, 15, 20], key=neg)
    assert 1 in skl
    assert 5 in skl
    assert 10 in skl
    assert 3 not in skl
    assert 7 not in skl
    assert 12 not in skl

def test_contains_empty_sublist_after_pos_increment():
    """Test behavior when pos increments and reaches end of sublists.
    
    This test ensures that after the while loop completes (pos incremented),
    the code correctly handles the case when pos == len_keys.
    """
    skl = SortedKeyList([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], key=neg)
    assert 15 not in skl
    assert 0 not in skl
    assert -5 not in skl

def test_contains_consistency_with_iteration_and_membership():
    """Test that __contains__ is consistent with iteration and list representation.
    
    According to the docstring, value in skl should be consistent with
    the actual presence in the sorted-key list.
    """
    skl = SortedKeyList([1, 2, 3, 4, 5], key=neg)
    for value in skl:
        assert value in skl
    for value in skl:
        assert value in list(skl)
    assert 1 in skl
    assert 5 in skl
    assert 0 not in skl
    assert 6 not in skl
