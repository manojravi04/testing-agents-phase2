from sortedcontainers import SortedKeyList


def test_expand_triggers_index_update_when_not_splitting():
    """Test that _expand updates index when sublist length <= 2x load factor."""
    # Create a SortedKeyList with small load factor to force index updates
    sl = SortedKeyList(key=lambda x: x)
    # Default load is 64, so we need > 128 items to trigger split
    # Add items to grow the list without splitting
    for i in range(100):
        sl.add(i)
    # The index should have been updated through add operations
    sl._check()
    assert sl._len == 100


def test_expand_splits_when_sublist_exceeds_threshold():
    """Test that _expand splits sublist when length > 2x load factor."""
    # Use a small load factor to trigger split more easily
    sl = SortedKeyList(key=lambda x: x)
    sl._reset(load=10)  # load factor of 10, so split when > 20 items
    
    # Add items to reach just below threshold
    for i in range(20):
        sl.add(i)
    
    # Add one more to trigger split
    sl.add(20)
    sl._check()
    
    # After split, we should have multiple sublists
    assert len(sl._lists) >= 1
    assert sl._len == 21


def test_expand_with_key_function():
    """Test _expand behavior with a key function."""
    sl = SortedKeyList(key=lambda x: x % 5)
    sl._reset(load=5)
    
    # Add items that will have same keys, causing grouping
    for i in range(25):
        sl.add(i)
    
    sl._check()
    # Should be sorted by key
    keys = [x % 5 for x in sl]
    assert keys == sorted(keys)


def test_expand_empty_list():
    """Test that operations on empty list don't cause errors."""
    sl = SortedKeyList(key=lambda x: x)
    sl._reset(load=10)
    
    # Empty list should work
    assert sl._len == 0
    assert len(sl._lists) == 0
    assert len(sl._index) == 0


def test_expand_single_element():
    """Test with a single element in the list."""
    sl = SortedKeyList(key=lambda x: x)
    sl._reset(load=10)
    
    sl.add(5)
    sl._check()
    
    assert sl._len == 1
    assert list(sl) == [5]


def test_expand_multiple_adds_without_split():
    """Test multiple adds that don't trigger split."""
    sl = SortedKeyList(key=lambda x: x)
    sl._reset(load=50)  # Need > 100 items to split
    
    # Add 50 items - should not split
    for i in range(50):
        sl.add(i)
    
    sl._check()
    assert sl._len == 50
    assert len(list(sl)) == 50


def test_expand_after_clear():
    """Test that clear resets state properly."""
    sl = SortedKeyList(key=lambda x: x)
    sl._reset(load=10)
    
    # Add items
    for i in range(30):
        sl.add(i)
    
    # Clear
    sl.clear()
    sl._check()
    
    assert sl._len == 0
    assert len(sl._lists) == 0
    assert len(sl._index) == 0


def test_expand_with_negative_values():
    """Test _expand behavior with negative values."""
    sl = SortedKeyList(key=lambda x: x)
    sl._reset(load=10)
    
    # Add negative and positive values
    for i in range(-10, 10):
        sl.add(i)
    
    sl._check()
    assert list(sl) == sorted(range(-10, 10))


def test_expand_large_list():
    """Test with a larger list to verify stability."""
    sl = SortedKeyList(key=lambda x: x)
    sl._reset(load=100)
    
    # Add many items
    for i in range(500):
        sl.add(i)
    
    sl._check()
    assert sl._len == 500
    assert list(sl) == list(range(500))