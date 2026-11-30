from sortedcontainers import SortedKeyList


def test_discard_value_with_same_key_in_same_sublist():
    """Discard a value that has matching key but different actual value."""
    # With key=lambda x: x, all values have unique keys
    # We need multiple values with same key to trigger the while loop
    
    # Using modulo key to create multiple values with same key
    def modulo(x):
        return x % 10
    
    sl = SortedKeyList([1, 11, 21, 2, 12], key=modulo)
    # Keys: [1, 1, 1, 2, 2]
    # Values: [1, 11, 21, 2, 12]
    # Discard 11: should find key 1, but value 1 != 11, so idx += 2
    # Then check next entry with key 1 (value 21), still != 11
    # Should continue searching
    sl.discard(11)
    assert list(sl) == [1, 21, 2, 12]


def test_discard_value_with_same_key_in_next_sublist():
    """Discard a value that requires moving to next sublist."""
    def modulo(x):
        return x % 10
    
    sl = SortedKeyList([1, 11, 21, 12, 13], key=modulo)
    # Keys: [1, 1, 1, 2, 2]
    # Values: [1, 11, 21, 12, 13]
    # Discard 11: key matches at first position, value doesn't match
    # idx += 2, now idx=2, len_sublist=3, so idx != len_sublist
    # Continue checking next position with same key
    # Actually this should find 11 at position 1, idx=1
    sl.discard(11)
    assert list(sl) == [1, 21, 12, 13]


def test_discard_nonexistent_value_with_matching_key():
    """Discard a value that doesn't exist but has matching key."""
    def modulo(x):
        return x % 10
    
    sl = SortedKeyList([1, 11, 21], key=modulo)
    # Keys: [1, 1, 1]
    # Values: [1, 11, 21]
    # Try to discard 99 - key would be 9, no match
    # But let's try to discard something with key 1 that doesn't exist
    # 99 has key 9, so it won't match key 1
    # Need a value with key that exists but value doesn't
    
    # Actually discard(99) with modulo key:
    # key = 99 % 10 = 9
    # Find position in _maxes for key 9
    # If no key 9 exists, returns early
    # So we need key to exist but value not exist
    
    sl = SortedKeyList([1, 11, 21], key=modulo)
    # Try to discard 99 - key=9, but maxes has [1, 2]
    # pos for key 9 would be 2 (len of maxes), so returns early
    sl.discard(99)
    assert list(sl) == [1, 11, 21]


def test_discard_value_after_key_match_multiple_entries():
    """Test discard when key matches multiple entries but value doesn't."""
    def modulo(x):
        return x % 10
    
    sl = SortedKeyList([5, 15, 25, 35], key=modulo)
    # Keys: [5, 5, 5, 5]
    # Values: [5, 15, 25, 35]
    # All have same key 5
    # Discard 15: should find key 5, check value 5 != 15
    # idx += 2, continue to next entry
    # Find value 15 at second position
    sl.discard(15)
    assert list(sl) == [5, 25, 35]


def test_discard_value_at_end_of_sublist_with_same_key():
    """Discard value at end of sublist where key matches."""
    def modulo(x):
        return x % 10
    
    sl = SortedKeyList([5, 15, 25, 35, 45], key=modulo)
    # Keys: [5, 5, 5, 5, 5]
    # Values: [5, 15, 25, 35, 45]
    # Discard 45: should traverse all entries with key 5
    sl.discard(45)
    assert list(sl) == [5, 15, 25, 35]


def test_discard_value_with_key_function_multiple_sublists():
    """Discard value that requires searching across multiple key groups."""
    def modulo(x):
        return x % 10
    
    sl = SortedKeyList([1, 2, 11, 12, 21, 22], key=modulo)
    # Keys: [1, 2, 1, 2, 1, 2]
    # Values: [1, 2, 11, 12, 21, 22]
    # Sorted by key: entries with key 1 come before key 2
    # Discard 11: key=1, should find in first group
    sl.discard(11)
    assert list(sl) == [1, 2, 12, 21, 22]


def test_discard_value_not_in_list_but_key_matches():
    """Discard value that has a key that exists but value doesn't."""
    def modulo(x):
        return x % 10
    
    sl = SortedKeyList([1, 11, 21], key=modulo)
    # Keys: [1, 1, 1]
    # Values: [1, 11, 21]
    # Try to discard 31 (key=1) but it's not in the list
    # Should search through all entries with key 1, not find 31
    sl.discard(31)
    assert list(sl) == [1, 11, 21]


def test_discard_value_with_many_same_keys():
    """Discard value among many entries with same key."""
    def modulo(x):
        return x % 10
    
    sl = SortedKeyList([1, 11, 21, 31, 41, 51], key=modulo)
    # Keys: [1, 1, 1, 1, 1, 1]
    # Values: [1, 11, 21, 31, 41, 51]
    # Discard 31: should traverse through entries
    sl.discard(31)
    assert list(sl) == [1, 11, 21, 41, 51]