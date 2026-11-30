from sortedcontainers import SortedKeyList


def test_contains_value_in_first_sublist_with_multiple_sublists():
    """Test contains when value is in the first sublist of multiple sublists."""
    # Using key that creates multiple sublists
    # key = lambda x: x // 10 creates sublists: [0-9], [10-19], [20-29], ...
    skl = SortedKeyList([5, 15, 25, 35, 45], key=lambda x: x // 10)
    
    # 5 is in first sublist (key 0), 15 in second (key 1), etc.
    # Search for 5 - should find it in first sublist
    assert 5 in skl
    assert 15 in skl
    assert 25 in skl
    assert 35 in skl
    assert 45 in skl


def test_contains_value_not_in_any_sublist():
    """Test contains when value is not in any sublist."""
    skl = SortedKeyList([5, 15, 25, 35, 45], key=lambda x: x // 10)
    
    # 7 is in first sublist (key 0)
    # 17 is in second sublist (key 1)
    # 27 is in third sublist (key 2)
    # 37 is in fourth sublist (key 3)
    # 47 is in fifth sublist (key 4)
    # Search for 7 - should not find it
    assert 7 not in skl
    assert 17 not in skl
    assert 27 not in skl


def test_contains_with_empty_sublists_at_end():
    """Test contains after removing elements from end of list."""
    # Create list with multiple sublists
    skl = SortedKeyList([5, 15, 25, 35, 45, 55, 65, 75, 85, 95], key=lambda x: x // 10)
    
    # Verify all exist initially
    assert 5 in skl
    assert 55 in skl
    assert 95 in skl
    
    # Remove elements from the end
    skl.remove(95)
    assert 95 not in skl
    assert 85 in skl
    
    skl.remove(85)
    assert 85 not in skl
    assert 75 in skl
    
    # Now test contains on remaining elements
    assert 5 in skl
    assert 55 in skl
    assert 75 in skl


def test_contains_with_all_same_key():
    """Test contains when all values map to same key."""
    # All values have key 0 when divided by 100
    skl = SortedKeyList([5, 15, 25, 35, 45], key=lambda x: x // 100)
    
    # All values should be found
    assert 5 in skl
    assert 15 in skl
    assert 25 in skl
    assert 35 in skl
    assert 45 in skl
    
    # Values with same key but not in list should not be found
    assert 100 not in skl
    assert 200 not in skl


def test_contains_value_between_sublists():
    """Test contains when searching for key between sublists."""
    # Create sublists with gaps
    skl = SortedKeyList([5, 15, 25, 35, 45], key=lambda x: x // 10)
    
    # 5 has key 0, 15 has key 1, 25 has key 2, etc.
    # Search for value with key 0.5 - doesn't exist
    # Search for value with key 0.9 - doesn't exist
    # Search for value with key 1.5 - doesn't exist
    
    # These should not be found
    assert 4 not in skl  # key 0, but 5 is the only value with key 0
    assert 14 not in skl  # key 1, but 15 is the only value with key 1
    assert 24 not in skl  # key 2, but 25 is the only value with key 2


def test_contains_after_removing_from_middle():
    """Test contains after removing elements from middle of list."""
    skl = SortedKeyList([5, 15, 25, 35, 45, 55, 65], key=lambda x: x // 10)
    
    # All should exist
    assert 5 in skl
    assert 25 in skl
    assert 55 in skl
    
    # Remove middle element
    skl.remove(25)
    assert 25 not in skl
    assert 5 in skl
    assert 55 in skl
    
    # List should still be sorted by key
    assert list(skl) == [5, 15, 35, 45, 55, 65]


def test_contains_with_empty_list_after_clear():
    """Test contains on empty list after clearing."""
    skl = SortedKeyList([5, 15, 25, 35, 45], key=lambda x: x // 10)
    
    # Clear the list
    skl.clear()
    
    # All should return False
    assert 5 not in skl
    assert 15 not in skl
    assert 100 not in skl
    assert -100 not in skl