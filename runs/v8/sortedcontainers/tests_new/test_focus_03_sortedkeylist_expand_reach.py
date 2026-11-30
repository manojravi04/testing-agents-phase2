from sortedcontainers import SortedKeyList


def test_expand_index_non_empty_triggers():
    """Test _expand when _index is non-empty (triggers the else branch)."""
    # Create a SortedKeyList with small load factor
    sl = SortedKeyList(key=lambda x: x)
    sl._reset(2)  # Load factor 2, split threshold is 4
    
    # Add items to populate _index and trigger _expand without splitting
    # With load=2, a sublist can have up to 4 items before splitting
    for i in range(3):
        sl.add(i)
    
    # _index should be non-empty after adding items
    assert len(sl._index) > 0, "_index should be populated when items added"
    # When _expand runs without splitting, it increments _index values
    assert sl._index[0] > 0, "_index[0] should be incremented when _expand runs"


def test_expand_index_child_calculation_positive():
    """Test that child calculation works correctly in _expand when _index is non-empty."""
    sl = SortedKeyList(key=lambda x: x)
    sl._reset(2)  # Load factor 2, split threshold is 4
    
    # Add items to populate _index
    for i in range(4):
        sl.add(i)
    
    # _index should have been populated with child values during expansion
    assert sl._index[0] > 0, "Index should be incremented when _expand runs"


def test_expand_index_increment_by_one():
    """Test that _index values are incremented by 1, not 0 or 2."""
    sl = SortedKeyList(key=lambda x: x)
    sl._reset(3)  # Load factor 3, split threshold is 6
    
    # Add items to trigger _expand without splitting
    for i in range(5):
        sl.add(i)
    
    # Index should be incremented (by 1 each time _expand runs without split)
    # Each _expand without split increments the index by 1
    assert sl._index[0] == 1, "Index should be incremented by 1"


def test_expand_index_multiple_expansions():
    """Test repeated _expand calls increment index multiple times."""
    sl = SortedKeyList(key=lambda x: x)
    sl._reset(3)  # Load factor 3, split threshold is 6
    
    # First expansion
    for i in range(5):
        sl.add(i)
    
    # Second expansion
    for i in range(5, 10):
        sl.add(i)
    
    # Index should have been incremented twice (once per expansion without split)
    assert sl._index[0] == 2, "Index should be incremented twice"


def test_expand_index_with_custom_key():
    """Test _expand with a custom key function when _index is non-empty."""
    sl = SortedKeyList(key=lambda x: x % 3)
    sl._reset(2)  # Load factor 2
    
    # Add items that will trigger _expand without splitting
    for i in range(4):
        sl.add(i)
    
    # Index should be incremented even with custom key
    assert sl._index[0] > 0, "Index should be incremented with custom key"


def test_expand_index_child_loop_reaches_root():
    """Test that the while loop in _expand reaches the root (child becomes 0)."""
    sl = SortedKeyList(key=lambda x: x)
    sl._reset(2)  # Load factor 2
    
    # Add items to populate _index
    for i in range(4):
        sl.add(i)
    
    # The while loop: child = (child - 1) >> 1
    # This loop continues until child becomes 0
    # Then _index[0] is incremented
    # Index values should be positive after the loop completes
    assert all(v >= 0 for v in sl._index), "Index values should be non-negative"
    assert sl._index[0] > 0, "_index[0] should be incremented after loop"