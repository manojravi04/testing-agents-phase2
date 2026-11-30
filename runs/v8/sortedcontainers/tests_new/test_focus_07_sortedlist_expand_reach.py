from sortedcontainers import SortedList


def test_expand_index_update_path_empty_index():
    """Test that _expand works when _index is empty (no update needed)."""
    sl = SortedList()
    # Add elements to trigger expansion
    for i in range(10):
        sl.add(i)
    
    # After expansion, _index should be empty
    assert sl._index == []
    # List should have been split into multiple sublists
    assert len(sl._lists) >= 2


def test_expand_index_update_path_nonempty_index():
    """Test that _expand updates index when _index is non-empty and no expansion needed."""
    sl = SortedList()
    # Add enough elements to populate _index but stay under expansion threshold
    # Default load factor is 4, so expansion at > 8 elements
    # Add 8 elements - should populate _index but not trigger expansion
    for i in range(8):
        sl.add(i)
    
    # _index should have values now (after 8 elements)
    assert sl._index is not None
    assert len(sl._index) >= 1
    
    # Call _expand with pos=0 - should update index but not expand
    sl._expand(0)
    
    # Index should be updated (incremented)
    assert sl._index[0] > 0
    # List should still be one sublist (no expansion)
    assert len(sl._lists) == 1
    assert len(sl._lists[0]) == 8


def test_expand_with_many_elements():
    """Test expansion with many elements to verify proper splitting."""
    sl = SortedList()
    # Add many elements to trigger multiple expansions
    for i in range(20):
        sl.add(i)
    
    # Should have multiple sublists after expansion
    assert len(sl._lists) >= 2
    # Total elements should still be 20
    assert sum(len(lst) for lst in sl._lists) == 20
    # Index should be empty after expansion
    assert sl._index == []


def test_expand_with_duplicates():
    """Test expansion handles duplicates correctly."""
    sl = SortedList()
    # Add many duplicates to trigger expansion
    for _ in range(12):
        sl.add(0)
    
    # Should have expanded into multiple sublists
    assert len(sl._lists) >= 2
    # Total count should still be 12
    assert sl.count(0) == 12


def test_expand_boundary_no_expansion():
    """Test that list at exactly 2*load factor does not expand."""
    sl = SortedList()
    # Default load factor is 4, so 2*load = 8
    # Add exactly 8 elements - should NOT expand
    for i in range(8):
        sl.add(i)
    
    # Should still be one sublist
    assert len(sl._lists) == 1
    assert len(sl._lists[0]) == 8
    # Index should have values (not cleared)
    assert sl._index is not None


def test_expand_just_over_boundary():
    """Test that list just over 2*load factor does expand."""
    sl = SortedList()
    # Add 8 elements (at threshold)
    for i in range(8):
        sl.add(i)
    # Add one more - should trigger expansion (9 > 8)
    sl.add(9)
    
    # Should have multiple sublists now
    assert len(sl._lists) >= 2
    # Index should be cleared after expansion
    assert sl._index == []


def test_expand_via_multiplication():
    """Test expansion triggered by multiplication operation."""
    sl = SortedList(range(5))
    # Multiply to trigger expansion
    sl *= 3
    
    # Should have expanded
    assert len(sl._lists) >= 2
    # Index should be empty after expansion
    assert sl._index == []
    # Total elements should be 15 (5 * 3)
    assert len(sl) == 15


def test_expand_small_list_no_change():
    """Test that small list doesn't trigger expansion."""
    sl = SortedList(range(3))
    
    # Small list should not expand
    assert len(sl._lists) == 1
    assert sl._index is not None
    
    # Call _expand on small list
    sl._expand(0)
    
    # Should still be one sublist
    assert len(sl._lists) == 1
    assert sl._index is not None