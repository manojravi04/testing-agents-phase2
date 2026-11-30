from sortedcontainers import SortedList


def test_expand_triggers_on_threshold():
    """Test that _expand is triggered when sublist exceeds 2*load factor."""
    sl = SortedList()
    # Default load factor is 4, so expansion happens at > 8 elements
    # Add 8 elements - should not trigger expansion yet (8 is not > 8)
    for i in range(8):
        sl.add(i)
    # After 8 elements, _lists[0] should still have 8 elements
    assert len(sl._lists[0]) == 8
    
    # Add one more - should trigger expansion (9 > 8)
    sl.add(9)
    # Now should have 2 sublists
    assert len(sl._lists) == 2
    assert len(sl._lists[0]) == 8
    assert len(sl._lists[1]) == 1


def test_expand_updates_index_correctly():
    """Test that _expand properly updates the index after splitting."""
    sl = SortedList()
    # Build up to trigger expansion
    for i in range(8):
        sl.add(i)
    sl.add(9)  # Triggers expansion
    
    # After expansion, the index should be correctly set up
    # The index represents cumulative lengths of sublists
    assert sl._index[0] == len(sl._lists[0])  # First sublist length
    assert sl._index[1] == len(sl._lists[0]) + len(sl._lists[1])  # Total


def test_expand_empty_list():
    """Test that expansion works correctly with an initially empty list."""
    sl = SortedList()
    # Start empty and add enough to trigger expansion
    for i in range(10):
        sl.add(i)
    
    # Should have split into multiple sublists
    assert len(sl._lists) >= 2
    # Total elements should be 10
    assert sum(len(lst) for lst in sl._lists) == 10


def test_expand_with_duplicates():
    """Test that expansion handles duplicate values correctly."""
    sl = SortedList()
    # Add many duplicates to trigger expansion
    for _ in range(10):
        sl.add(0)
    
    # Should have expanded
    assert len(sl._lists) >= 2
    # Total count should still be 10
    assert sl.count(0) == 10


def test_expand_boundary_exactly_at_limit():
    """Test behavior when sublist is exactly at the threshold (not expanded)."""
    sl = SortedList()
    # Add 8 elements - exactly at 2*load (4*2=8), should NOT expand
    for i in range(8):
        sl.add(i)
    
    # Should still be one sublist with 8 elements
    assert len(sl._lists) == 1
    assert len(sl._lists[0]) == 8


def test_expand_just_past_limit():
    """Test behavior when sublist is just past the threshold (should expand)."""
    sl = SortedList()
    # Add 8 elements
    for i in range(8):
        sl.add(i)
    
    # Now add one more - should trigger expansion
    sl.add(9)
    
    # Should have split
    assert len(sl._lists) == 2
    assert sum(len(lst) for lst in sl._lists) == 9


def test_expand_maintains_sorted_order():
    """Test that expansion maintains the sorted order of elements."""
    sl = SortedList()
    # Add elements in reverse order to trigger expansion
    for i in range(10, 0, -1):
        sl.add(i)
    
    # Should still be sorted
    assert list(sl) == list(range(1, 11))


def test_expand_with_key_function():
    """Test that expansion works correctly with a key function."""
    sl = SortedList(key=lambda x: -x)  # Sort in descending order
    # Add enough elements to trigger expansion
    for i in range(10):
        sl.add(i)
    
    # Should have expanded
    assert len(sl._lists) >= 2
    # Elements should still be in correct sorted order (descending)
    assert list(sl) == list(range(10, -1, -1))