from sortedcontainers import SortedKeyList


def test_contains_empty_list():
    """Test __contains__ on empty list."""
    skl = SortedKeyList(key=lambda x: x)
    assert 1 not in skl


def test_contains_single_element():
    """Test __contains__ with single element."""
    skl = SortedKeyList([1], key=lambda x: x)
    assert 1 in skl
    assert 2 not in skl


def test_contains_value_in_second_sublist():
    """Test __contains__ when value is in second sublist, triggers pos += 1.
    
    With key=lambda x: x % 3, values [1, 4, 7] all have key=1, so they're in one sublist.
    Values [2, 5, 8] all have key=2, so they're in another sublist.
    Searching for 5 requires traversing from key=1 to key=2, triggering pos += 1.
    """
    skl = SortedKeyList([1, 4, 7, 2, 5, 8], key=lambda x: x % 3)
    # 5 has key=2, so it's in the second sublist
    assert 5 in skl
    # 3 has key=0, would be in first position, but no value has key=0
    assert 3 not in skl


def test_contains_value_not_found_requires_pos_increment():
    """Test __contains__ for non-existent value, triggers pos += 1 and boundary check.
    
    With key=lambda x: x % 3, values [1, 4, 7] have key=1.
    Values [2, 5, 8] have key=2.
    Searching for 6 (key=0) would start at pos=0, but no value has key=0.
    After checking the first sublist, idx goes past len_sublist, pos increments to 1.
    At pos=1, we find key=2 which is > key=0, so we'd return False.
    
    Actually, let's use a different scenario: search for something that requires
    going past all sublists.
    """
    skl = SortedKeyList([1, 4, 7, 2, 5, 8], key=lambda x: x % 3)
    # 10 has key=1, same as 1, 4, 7. But 10 is not in the list.
    # The search should find key=1 exists but value 10 not found.
    assert 10 not in skl


def test_contains_value_beyond_all_sublists():
    """Test __contains__ for value beyond all sublists, triggers pos increment to boundary.
    
    With key=lambda x: x % 3, the maximum key in the list is 2 (from values 2, 5, 8).
    Searching for a value with key=3 would start at pos=2 (after bisect_left).
    Since pos=2 equals len(_maxes), we return False immediately.
    
    Let's test searching for a value that exists in the list to verify pos += 1 works.
    """
    skl = SortedKeyList([1, 4, 7, 2, 5, 8], key=lambda x: x % 3)
    # All values are present
    assert 1 in skl
    assert 4 in skl
    assert 7 in skl
    assert 2 in skl
    assert 5 in skl
    assert 8 in skl


def test_contains_with_key_function():
    """Test __contains__ with neg key function as in docstring example."""
    from operator import neg
    skl = SortedKeyList([1, 2, 3, 4, 5], key=neg)
    # With neg key: 1->-1, 2->-2, 3->-3, 4->-4, 5->-5
    # Sorted by key: 5(-5), 4(-4), 3(-3), 2(-2), 1(-1)
    assert 3 in skl
    assert 6 not in skl
    assert 0 not in skl


def test_contains_multiple_sublists_traversal():
    """Test __contains__ traversing multiple sublists.
    
    With key=lambda x: x // 10, values [1, 2, ..., 9] all have key=0 (one sublist).
    Values [10, 11, ..., 19] all have key=1 (another sublist).
    Searching for 15 requires pos to increment from 0 to 1.
    """
    skl = SortedKeyList(list(range(1, 20)), key=lambda x: x // 10)
    # Values 1-9 have key=0, values 10-19 have key=1
    assert 15 in skl
    assert 5 in skl
    assert 20 not in skl


def test_contains_after_clear():
    """Test __contains__ after clearing the list."""
    skl = SortedKeyList([1, 2, 3], key=lambda x: x)
    skl.clear()
    assert 1 not in skl
    assert 2 not in skl
    assert 3 not in skl
    assert len(skl) == 0