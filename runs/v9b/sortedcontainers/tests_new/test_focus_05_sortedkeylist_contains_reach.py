from sortedcontainers import SortedKeyList

def test_contains_value_requires_multiple_pos_increments():
    """Test __contains__ that requires traversing multiple key groups.
    
    With key=lambda x: x % 4, values are grouped by their key value.
    [1, 5, 9] have key=1, [2, 6, 10] have key=2, [3, 7, 11] have key=3.
    Searching for a value that exists in a later group but not in earlier groups
    will trigger pos += 1 when idx goes past len_sublist.
    
    Step by step for value 7 (key=3):
    - _maxes = [1, 2, 3]
    - bisect_left(_maxes, 3) = pos=2
    - _keys[2] = [3, 7, 11], len_sublist = 3
    - bisect_left([3, 7, 11], 3) = idx=0
    - _keys[2][0] = 3 == key, check _lists[2][0] = 3 != 7
    - idx -= 1 => idx = -1
    - idx == len_sublist? No (-1 != 3)
    - Continue loop...
    - _keys[2][-1] = 11 != 3, return False
    
    Actually we need to test a value that exists. Let's search for 7.
    """
    skl = SortedKeyList([1, 5, 9, 2, 6, 10, 3, 7, 11], key=lambda x: x % 4)
    assert 7 in skl

def test_contains_value_not_found_requires_pos_increment():
    """Test __contains__ for non-existent value that requires pos increment.
    
    With key=lambda x: x % 4, groups are:
    - key=1: [1, 5, 9]
    - key=2: [2, 6, 10]
    - key=3: [3, 7, 11]
    
    Search for 8 (key=0). Since key=0 doesn't exist in _maxes,
    bisect_left returns pos=0. We check the first group (key=1).
    8 has key=0, so bisect_left([1, 5, 9], 0) = idx=0.
    _keys[0][0] = 1 != 0, return False immediately.
    
    Let's try searching for a value whose key exists but value doesn't,
    requiring us to check multiple positions in the same group.
    """
    skl = SortedKeyList([1, 5, 9, 2, 6, 10, 3, 7, 11], key=lambda x: x % 4)
    assert 14 not in skl

def test_contains_value_at_boundary_of_key_groups():
    """Test __contains__ where value is at the end of one key group.
    
    With key=lambda x: x % 3:
    - key=1: [1, 4, 7]
    - key=2: [2, 5, 8]
    
    Search for 7 (last element of key=1 group).
    """
    skl = SortedKeyList([1, 4, 7, 2, 5, 8], key=lambda x: x % 3)
    assert 7 in skl
    assert 8 in skl

def test_contains_value_requires_pos_increment_from_middle():
    """Test __contains__ where we need to increment pos after checking a group.
    
    This tests the scenario where idx goes past len_sublist after decrementing.
    
    With key=lambda x: x % 2:
    - key=0: [2, 4, 6]
    - key=1: [1, 3, 5, 7, 9]
    
    Search for 9 (key=1).
    """
    skl = SortedKeyList([2, 4, 6, 1, 3, 5, 7, 9], key=lambda x: x % 2)
    assert 9 in skl

def test_contains_value_not_found_in_middle_group():
    """Test __contains__ for value not found, requires checking multiple positions.
    
    With key=lambda x: x % 2:
    - key=0: [2, 4, 6]
    - key=1: [1, 3, 5, 7, 9]
    
    Search for 10 (key=0). 10 is not in the key=0 group.
    """
    skl = SortedKeyList([2, 4, 6, 1, 3, 5, 7, 9], key=lambda x: x % 2)
    assert 10 not in skl

def test_contains_value_requires_pos_increment_to_next_group():
    """Test __contains__ where pos must increment to find the value.
    
    With key=lambda x: x % 5:
    - key=0: [5, 10, 15]
    - key=1: [1, 6, 11, 16]
    - key=2: [2, 7, 12, 17]
    - key=3: [3, 8, 13, 18]
    - key=4: [4, 9, 14, 19]
    
    Search for 17 (key=2).
    """
    skl = SortedKeyList([5, 10, 15, 1, 6, 11, 16, 2, 7, 12, 17, 3, 8, 13, 18, 4, 9, 14, 19], key=lambda x: x % 5)
    assert 17 in skl
    assert 20 not in skl

def test_contains_value_beyond_last_group():
    """Test __contains__ for value with key beyond all groups.
    
    With key=lambda x: x % 3:
    - key=0: [] (no values)
    - key=1: [1, 4, 7]
    - key=2: [2, 5, 8]
    
    Search for 3 (key=0). Key=0 doesn't exist in _maxes, so bisect_left returns 0.
    """
    skl = SortedKeyList([1, 4, 7, 2, 5, 8], key=lambda x: x % 3)
    assert 3 not in skl
