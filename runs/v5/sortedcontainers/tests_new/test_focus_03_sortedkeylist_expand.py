from sortedcontainers import SortedKeyList


def test_expand_triggers_index_update():
    """Test that index is updated when sublist doesn't need splitting."""
    # Create a SortedKeyList with a key function
    slt = SortedKeyList(key=lambda x: x % 3)
    
    # Add enough items to trigger index updates but not splitting
    # With load=4, we need items to trigger the else branch
    # The index should be updated through the traversal from child to root
    slt.add(0)
    slt.add(1)
    slt.add(2)
    slt.add(3)
    slt.add(4)
    slt.add(5)
    
    # Verify the list is sorted by key
    keys = [x % 3 for x in slt]
    assert keys == sorted(keys)
    
    # Verify we can iterate and get correct values
    assert list(slt) == [0, 1, 2, 3, 4, 5]


def test_expand_splits_large_sublist():
    """Test that sublists are split when they exceed 2x load factor."""
    # Create a SortedKeyList with a key function
    slt = SortedKeyList(key=lambda x: x % 10)
    
    # Add many items with same key to force a large sublist
    # With load=4, we need more than 8 items with same key to trigger split
    for i in range(100):
        slt.add(i)
    
    # Verify the list is still sorted by key
    keys = [x % 10 for x in slt]
    assert keys == sorted(keys)
    
    # Verify we can iterate and get correct values
    assert list(slt) == list(range(100))


def test_expand_with_empty_key_function():
    """Test expand behavior with identity key function."""
    slt = SortedKeyList()
    
    # Add items that will trigger index updates
    for i in range(10):
        slt.add(i)
    
    # Verify correct ordering
    assert list(slt) == list(range(10))
    
    # Add more items to potentially trigger split
    for i in range(10, 20):
        slt.add(i)
    
    assert list(slt) == list(range(20))


def test_expand_with_repeated_keys():
    """Test expand behavior with repeated key values."""
    slt = SortedKeyList(key=lambda x: x // 5)
    
    # Add items that will have same keys
    slt.add(0)
    slt.add(1)
    slt.add(2)
    slt.add(3)
    slt.add(4)  # All have key 0
    
    # Add items with different keys
    slt.add(5)
    slt.add(6)
    slt.add(7)
    slt.add(8)
    slt.add(9)  # All have key 1
    
    # Verify correct ordering by key
    assert list(slt) == [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]


def test_expand_after_multiple_adds():
    """Test expand behavior after multiple add operations."""
    slt = SortedKeyList(key=lambda x: x % 7)
    
    # Add items in batches
    for batch in [[0, 1, 2], [3, 4, 5], [6, 7, 8], [9, 10, 11]]:
        for item in batch:
            slt.add(item)
    
    # Verify correct ordering
    keys = [x % 7 for x in slt]
    assert keys == sorted(keys)
    
    assert list(slt) == [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]


def test_expand_with_negative_numbers():
    """Test expand behavior with negative numbers."""
    slt = SortedKeyList(key=lambda x: abs(x))
    
    # Add negative and positive numbers
    slt.add(-5)
    slt.add(-3)
    slt.add(-1)
    slt.add(1)
    slt.add(3)
    slt.add(5)
    
    # Verify sorted by absolute value
    keys = [abs(x) for x in slt]
    assert keys == sorted(keys)
    
    assert list(slt) == [-5, -3, -1, 1, 3, 5]


def test_expand_with_large_values():
    """Test expand behavior with large integer values."""
    slt = SortedKeyList(key=lambda x: x % 100)
    
    # Add many items with various keys
    for i in range(1000):
        slt.add(i)
    
    # Verify correct ordering
    keys = [x % 100 for x in slt]
    assert keys == sorted(keys)
    
    assert list(slt) == list(range(1000))


def test_expand_with_zero_and_one():
    """Test expand behavior with edge case values."""
    slt = SortedKeyList(key=lambda x: x % 2)
    
    # Add items including 0 and 1
    slt.add(0)
    slt.add(1)
    slt.add(2)
    slt.add(3)
    
    # Verify correct ordering
    assert list(slt) == [0, 2, 1, 3]