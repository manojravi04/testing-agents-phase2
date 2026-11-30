from sortedcontainers import SortedKeyList


def test_contains_traverses_multiple_sublists_same_key():
    """Test __contains__ when searching through multiple values with same key.
    
    This tests the code path where idx decrements and eventually triggers
    the while loop condition idx == len_sublist, moving to next sublist.
    
    With key=lambda x: x % 10, values 10, 11, 12, 13, 14, 15 all have key 5.
    When searching for a value, the algorithm traverses through these sublists.
    """
    # Create list with multiple values sharing the same key
    # 10, 11, 12, 13, 14, 15 all have key 5 (10 % 10 = 0, 11 % 10 = 1, etc.)
    skl = SortedKeyList([10, 11, 12, 13, 14, 15], key=lambda x: x % 10)
    
    # Search for a value that exists - should traverse through sublists
    assert 12 in skl
    
    # Search for a non-existent value with matching key - should traverse all sublists
    assert 12 not in skl  # key matches but value doesn't exist
    
    # Search for value with different key
    assert 20 not in skl  # key 0, not in list


def test_contains_not_found_at_end_of_sublists():
    """Test __contains__ when key exists but value is not in any sublist.
    
    This forces the algorithm to traverse through multiple sublists and
    reach the end, triggering the pos += 1 line multiple times.
    """
    # Create list with multiple sublists
    # Values 10, 20, 30, 40, 50 all have key 0
    skl = SortedKeyList([10, 20, 30, 40, 50], key=lambda x: x % 10)
    
    # Search for non-existent value with matching key
    # This should traverse all sublists and then exit
    assert 15 not in skl  # key 5, not in list
    assert 25 not in skl  # key 5, not in list
    assert 35 not in skl  # key 5, not in list
    assert 45 not in skl  # key 5, not in list
    assert 55 not in skl  # key 5, not in list


def test_contains_found_in_middle_of_traversal():
    """Test __contains__ when value is found after traversing some sublists.
    
    This tests the code path where the algorithm finds the value
    after moving through multiple sublists.
    """
    # Create list with multiple key groups
    # Key 0: [10, 20, 30]
    # Key 1: [11, 21, 31]
    skl = SortedKeyList([10, 20, 30, 11, 21, 31], key=lambda x: x % 10)
    
    # Search for value in first key group
    assert 20 in skl
    
    # Search for value in second key group
    assert 21 in skl
    
    # Search for non-existent value
    assert 25 not in skl  # key 5, not in list


def test_contains_empty_list_after_traversal():
    """Test __contains__ with empty list after traversing sublists.
    
    This tests the edge case where the algorithm reaches the end
    of all sublists and the list is empty.
    """
    # Create list with multiple sublists
    skl = SortedKeyList([10, 20, 30], key=lambda x: x % 10)
    
    # Clear the list
    skl.clear()
    
    # Search for any value - should return False
    assert 10 not in skl
    assert 20 not in skl
    assert 30 not in skl
    assert 15 not in skl


def test_contains_key_function_multiple_sublists():
    """Test __contains__ with key function that creates multiple sublists.
    
    Using neg key function to create multiple sublists with same key.
    """
    from operator import neg
    
    # Create list with values that have same negated key
    # -5, -4, -3, -2, -1 all have different negated keys
    # But we can create same key with multiple values
    skl = SortedKeyList([5, 15, 25, 35, 45], key=lambda x: x % 10)
    
    # All have different keys: 5, 5, 5, 5, 5 (all % 10 = 5)
    # Search for existing values
    assert 5 in skl
    assert 15 in skl
    assert 25 in skl
    assert 35 in skl
    assert 45 in skl
    
    # Search for non-existing values with same key
    assert 10 not in skl  # key 0, not in list
    assert 20 not in skl  # key 0, not in list


def test_contains_boundary_key_values():
    """Test __contains__ at boundary of key ranges.
    
    Tests searching for values at the edges of the key range,
    which may trigger sublist traversal.
    """
    # Create list with range of values
    skl = SortedKeyList([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], key=lambda x: x % 5)
    
    # Key 0: [5, 10]
    # Key 1: [1, 6]
    # Key 2: [2, 7]
    # Key 3: [3, 8]
    # Key 4: [4, 9]
    
    # Search for values at boundary (key 0)
    assert 5 in skl
    assert 10 in skl
    
    # Search for values just past boundary
    assert 15 not in skl  # key 0, but not in list
    assert 25 not in skl  # key 0, but not in list
    
    # Search for values in different key groups
    assert 1 in skl  # key 1
    assert 6 in skl  # key 1
    assert 2 not in skl  # key 2, but not in list
    assert 7 not in skl  # key 2, but not in list