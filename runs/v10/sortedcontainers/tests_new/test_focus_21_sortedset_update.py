from sortedcontainers import SortedSet

def test_update_empty_set_rebuilds():
    """Empty set should rebuild list when adding values.
    
    With len(_set) = 0, condition 4 * len(values) > 0 is True for any non-empty values.
    This tests the rebuild path when the set is empty.
    """
    ss = SortedSet()
    result = ss.update([1, 2, 3])
    assert result is ss
    assert list(ss) == [1, 2, 3]

def test_update_small_set_triggers_rebuild():
    """Small set should rebuild list when adding values.
    
    With len(_set) = 1 and len(values) = 1, condition 4 * 1 > 1 is True.
    This tests the rebuild path for small existing sets.
    """
    ss = SortedSet([1])
    result = ss.update([2, 3])
    assert result is ss
    assert list(ss) == [1, 2, 3]

def test_update_at_boundary_no_rebuild():
    """Set at boundary should NOT rebuild.
    
    With len(_set) = 4 and len(values) = 1, condition 4 * 1 > 4 is False.
    This tests the incremental add path at the boundary.
    """
    ss = SortedSet([1, 2, 3, 4])
    result = ss.update([5])
    assert result is ss
    assert list(ss) == [1, 2, 3, 4, 5]

def test_update_just_past_boundary_triggers_rebuild():
    """Set just past boundary should rebuild.
    
    With len(_set) = 5 and len(values) = 1, condition 4 * 1 > 5 is False.
    With len(_set) = 4 and len(values) = 2, condition 4 * 2 > 4 is True.
    This tests the rebuild path when values are relatively large.
    """
    ss = SortedSet([1, 2, 3, 4])
    result = ss.update([5, 6])
    assert result is ss
    assert list(ss) == [1, 2, 3, 4, 5, 6]

def test_update_multiple_iterables():
    """Update with multiple iterables should work correctly.
    
    Values from all iterables should be combined and sorted.
    """
    ss = SortedSet([1, 3, 5])
    result = ss.update([2, 4], [6, 7])
    assert result is ss
    assert list(ss) == [1, 2, 3, 4, 5, 6, 7]

def test_update_with_duplicates():
    """Update should handle duplicates correctly.
    
    Duplicates within and across iterables should be deduplicated.
    """
    ss = SortedSet([1, 2, 3])
    result = ss.update([2, 3, 4], [3, 5, 5])
    assert result is ss
    assert list(ss) == [1, 2, 3, 4, 5]

def test_update_returns_self():
    """Update should return itself for chainability.
    
    The docstring states :return: itself
    """
    ss = SortedSet([1, 2, 3])
    result = ss.update([4, 5])
    assert result is ss

def test_update_with_empty_iterables():
    """Update with empty iterables should not change the set.
    
    Empty iterables contribute no values.
    """
    ss = SortedSet([1, 2, 3])
    result = ss.update([], [4, 5], [])
    assert result is ss
    assert list(ss) == [1, 2, 3, 4, 5]
