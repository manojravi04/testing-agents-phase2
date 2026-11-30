from sortedcontainers import SortedKeyList

def test_contains_with_multiple_sublists():
    """Test __contains__ traverses multiple sublists when key matches.
    
    This exercises the pos += 1 logic when idx wraps around after finding
    a matching key in an earlier sublist.
    """

    def key_func(x):
        return x // 10
    skl = SortedKeyList([0, 5, 10, 15, 20, 25], key=key_func)
    assert 5 in skl
    assert 15 in skl
    assert 25 in skl

def test_contains_not_found_in_later_sublist():
    """Test __contains__ returns False when value not found after traversing sublists.
    
    This exercises the pos += 1 and pos != len_keys logic when
    idx wraps around but value is not found.
    """

    def key_func(x):
        return x // 10
    skl = SortedKeyList([0, 5, 10, 15, 20, 25], key=key_func)
    assert 50 not in skl
    assert 25 in skl
    assert 30 not in skl

def test_contains_empty_list():
    """Test __contains__ with empty sorted-key list.
    
    This tests the early return when _maxes is empty.
    """
    skl = SortedKeyList()
    assert 0 not in skl
    assert 100 not in skl
    assert skl._maxes == []

def test_contains_after_multiple_additions():
    """Test __contains__ after adding multiple elements.
    
    This exercises the algorithm with dynamically growing sublists.
    """

    def key_func(x):
        return x // 5
    skl = SortedKeyList(key=key_func)
    skl.add(0)
    skl.add(5)
    skl.add(10)
    skl.add(15)
    assert 0 in skl
    assert 5 in skl
    assert 10 in skl
    assert 15 in skl
    assert list(skl) == [0, 5, 10, 15]
    assert 1 not in skl
    assert 6 not in skl

def test_contains_with_custom_key():
    """Test __contains__ with custom key function.
    
    This tests the algorithm with a modulo key that creates multiple groups.
    """

    def key_func(x):
        return x % 3
    skl = SortedKeyList([0, 1, 2, 3, 4, 5, 6, 7, 8], key=key_func)
    assert 0 in skl
    assert 3 in skl
    assert 6 in skl
    assert 1 in skl
    assert 4 in skl
    assert 7 in skl
    assert 2 in skl
    assert 5 in skl
    assert 8 in skl
    assert 9 not in skl
    assert 10 not in skl

def test_contains_boundary_values():
    """Test __contains__ at boundary values.
    
    This tests edge cases for the search algorithm.
    """

    def key_func(x):
        return x // 10
    skl = SortedKeyList([0, 5, 10, 15, 20, 25], key=key_func)
    assert 0 in skl
    assert 9 not in skl
    assert 10 in skl
    assert 19 not in skl
    assert 20 in skl
    assert 29 not in skl
    assert -1 not in skl
    assert -5 not in skl
