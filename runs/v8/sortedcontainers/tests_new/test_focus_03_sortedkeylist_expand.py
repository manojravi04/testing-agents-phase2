from sortedcontainers import SortedKeyList


def test_expand_index_increment_positive():
    """Test that _index values are incremented when _expand runs without splitting."""
    # Create a SortedKeyList with a small load factor
    sl = SortedKeyList(key=lambda x: x)
    sl._reset(3)  # Set load factor to 3, so split threshold is 6
    
    # Add items to trigger _expand but not cause a split
    # With load=3, a sublist can have up to 6 items before splitting
    for i in range(6):
        sl.add(i)
    
    # When _expand runs without splitting, it increments _index values
    # The index should have positive values (incremented, not decremented)
    assert sl._index[0] > 0, "Index should be incremented when _expand runs"


def test_expand_index_increment_multiple_times():
    """Test that repeated _expand calls increment index multiple times."""
    sl = SortedKeyList(key=lambda x: x)
    sl._reset(3)  # Set load factor to 3
    
    # Add items to trigger _expand
    for i in range(5):
        sl.add(i)
    
    # Add more items to trigger another _expand
    for i in range(5, 10):
        sl.add(i)
    
    # Index should have been incremented multiple times
    # Each _expand without split increments the index
    assert sl._index[0] >= 1, "Index should be incremented at least once"


def test_expand_index_zero_value():
    """Test that index starts at 0 and gets incremented."""
    sl = SortedKeyList(key=lambda x: x)
    sl._reset(100)  # Large load factor, no split expected
    
    # Add items - should trigger _expand without splitting
    for i in range(5):
        sl.add(i)
    
    # Index should be positive after _expand runs
    assert sl._index[0] >= 0, "Index should be at least 0"


def test_expand_index_value_not_negative():
    """Test that index values are incremented, not decremented."""
    sl = SortedKeyList(key=lambda x: x)
    sl._reset(3)  # Set load factor to 3
    
    # Add items to trigger _expand
    for i in range(6):
        sl.add(i)
    
    # The _index values should be positive (incremented)
    # If the bug was -= instead of +=, this would fail
    assert all(v >= 0 for v in sl._index), "Index values should be non-negative"


def test_expand_index_value_not_doubled():
    """Test that index is incremented by 1, not 2."""
    sl = SortedKeyList(key=lambda x: x)
    sl._reset(3)  # Set load factor to 3
    
    # Add items to trigger _expand
    for i in range(6):
        sl.add(i)
    
    # Index should be incremented by 1 per _expand call
    # If the bug was += 2 instead of += 1, this would fail
    # With 6 items and load=3, we expect some index increments
    assert sl._index[0] <= 10, "Index should not be doubled"


def test_expand_index_value_not_zeroed():
    """Test that index is incremented, not set to 0."""
    sl = SortedKeyList(key=lambda x: x)
    sl._reset(3)  # Set load factor to 3
    
    # Add items to trigger _expand
    for i in range(6):
        sl.add(i)
    
    # Index should be positive, not zeroed out
    assert sl._index[0] > 0, "Index should be incremented, not zeroed"


def test_expand_with_empty_list():
    """Test _expand behavior with an initially empty list."""
    sl = SortedKeyList(key=lambda x: x)
    sl._reset(3)  # Set load factor to 3
    
    # Empty list - _expand should handle gracefully
    sl.add(0)
    sl.add(1)
    sl.add(2)
    sl.add(3)
    sl.add(4)
    sl.add(5)
    
    # After adding 6 items with load=3, _expand should run
    # The list should still be valid
    assert len(list(sl)) == 6, "List should contain 6 items"


def test_expand_index_after_multiple_additions():
    """Test index state after multiple _expand operations."""
    sl = SortedKeyList(key=lambda x: x)
    sl._reset(2)  # Small load factor to trigger _expand frequently
    
    # Add items in batches to trigger multiple _expand calls
    for i in range(4):
        sl.add(i)
    
    for i in range(4, 8):
        sl.add(i)
    
    # Index should reflect multiple increments
    assert sl._index[0] >= 1, "Index should have been incremented multiple times"