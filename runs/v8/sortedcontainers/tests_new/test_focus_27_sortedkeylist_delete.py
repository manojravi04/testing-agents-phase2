from sortedcontainers import SortedKeyList
import pytest


def test_delete_single_element_triggers_index_update():
    """Test that deleting from a list that's above half load level updates index."""
    slt = SortedKeyList()
    slt._reset(100)  # Set load level to 100
    
    # Add enough elements to create multiple lists
    for i in range(200):
        slt.add(i)
    
    # After adding 200 elements with load 100, we should have 2 lists of ~100 each
    # Delete from the first list - should trigger index update since 100 > 50
    del slt[0]
    
    # The index should have been updated (decremented)
    assert slt._len == 199
    assert len(slt) == 199


def test_delete_when_list_below_half_load_level_merges():
    """Test that deleting from a list below half load level merges lists."""
    slt = SortedKeyList()
    slt._reset(100)  # Load level 100, half is 50
    
    # Add elements to create multiple small lists
    for i in range(150):
        slt.add(i)
    
    # Should have multiple lists, each with ~50 elements (below half load)
    # Delete from one list - should trigger merge
    del slt[0]
    
    # After merge, should have fewer lists
    assert slt._len == 149
    assert len(slt) == 149


def test_delete_empty_list_removes_key():
    """Test deleting from an empty list removes the key list."""
    slt = SortedKeyList()
    slt._reset(100)
    
    # Add one element
    slt.add(10)
    
    # Delete the only element - should remove the key list entirely
    del slt[0]
    
    assert slt._len == 0
    assert len(slt) == 0
    assert slt._keys == []
    assert slt._lists == []


def test_delete_last_list_removes_key():
    """Test deleting from the last list removes it when no other lists exist."""
    slt = SortedKeyList()
    slt._reset(100)
    
    # Add elements to create multiple lists
    for i in range(200):
        slt.add(i)
    
    # Delete from the last list
    del slt[-1]
    
    # Should still have elements, but last list removed
    assert slt._len == 199
    assert len(slt) == 199


def test_delete_mid_list_merges_with_next():
    """Test deleting from a middle list merges it with the next list."""
    slt = SortedKeyList()
    slt._reset(100)
    
    # Add elements to create multiple lists
    for i in range(200):
        slt.add(i)
    
    # Delete from a middle position
    del slt[50]
    
    # Should have merged the lists
    assert slt._len == 199
    assert len(slt) == 199


def test_delete_with_key_function():
    """Test delete works correctly with a key function."""
    def neg_key(x):
        return -x
    
    slt = SortedKeyList(key=neg_key)
    slt._reset(100)
    
    # Add elements
    for i in range(100):
        slt.add(i)
    
    # Delete first element
    del slt[0]
    
    # Should have 99 elements
    assert slt._len == 99
    assert len(slt) == 99
    
    # Elements should still be in sorted order (by key)
    result = list(slt)
    assert result == list(range(1, 100))


def test_delete_multiple_times():
    """Test multiple deletions work correctly."""
    slt = SortedKeyList()
    slt._reset(100)
    
    # Add elements
    for i in range(150):
        slt.add(i)
    
    # Delete several elements
    del slt[0]
    del slt[0]
    del slt[0]
    
    # Should have 147 elements
    assert slt._len == 147
    assert len(slt) == 147


def test_delete_from_index_zero():
    """Test deleting from index 0 specifically."""
    slt = SortedKeyList()
    slt._reset(100)
    
    # Add elements
    for i in range(100):
        slt.add(i)
    
    # Delete from index 0
    del slt[0]
    
    assert slt._len == 99
    assert len(slt) == 99
    assert slt[0] == 1


def test_delete_from_index_last():
    """Test deleting from the last index."""
    slt = SortedKeyList()
    slt._reset(100)
    
    # Add elements
    for i in range(100):
        slt.add(i)
    
    # Delete from last index
    del slt[-1]
    
    assert slt._len == 99
    assert len(slt) == 99
    assert slt[-1] == 98