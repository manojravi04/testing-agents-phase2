from sortedcontainers import SortedKeyList


def test_contains_empty_list():
    """Test that empty list returns False."""
    skl = SortedKeyList()
    assert 1 not in skl


def test_contains_single_element():
    """Test contains with single element."""
    skl = SortedKeyList([1])
    assert 1 in skl
    assert 2 not in skl


def test_contains_multiple_elements():
    """Test contains with multiple elements."""
    skl = SortedKeyList([1, 2, 3])
    assert 1 in skl
    assert 2 in skl
    assert 3 in skl
    assert 0 not in skl
    assert 4 not in skl


def test_contains_with_key_function():
    """Test contains with key function (negates values)."""
    from operator import neg
    skl = SortedKeyList([1, 2, 3, 4, 5], key=neg)
    # With key=neg: values are sorted as 5, 4, 3, 2, 1
    assert 3 in skl
    assert 1 in skl
    assert 5 in skl
    assert 0 not in skl
    assert 6 not in skl


def test_contains_key_not_found_multiple_sublists():
    """Test contains when key doesn't exist, forcing traversal through sublists."""
    # Create a list with many elements to force multiple sublists
    skl = SortedKeyList(range(100), key=lambda x: x % 10)
    # Key function groups by modulo 10
    # We search for a value that doesn't exist
    assert 55 not in skl
    assert 77 not in skl
    assert 99 not in skl


def test_contains_key_found_in_second_sublist():
    """Test contains when key exists in second sublist."""
    # With modulo 10 key, values 10-19 all have key 0
    # Values 0-9 have key 0-9
    skl = SortedKeyList(list(range(20)), key=lambda x: x % 10)
    # Value 15 has key 5, should be found
    assert 15 in skl
    # Value 5 has key 5, should be found
    assert 5 in skl


def test_contains_value_not_in_any_sublist():
    """Test contains when value doesn't exist in any sublist."""
    skl = SortedKeyList([1, 3, 5, 7, 9], key=lambda x: x)
    # All odd numbers present, even numbers not
    assert 2 not in skl
    assert 4 not in skl
    assert 6 not in skl
    assert 8 not in skl


def test_contains_boundary_key():
    """Test contains at boundary of key range."""
    skl = SortedKeyList([1, 2, 3, 4, 5], key=lambda x: x * 2)
    # Keys are: 2, 4, 6, 8, 10
    assert 2 in skl  # value 1
    assert 4 in skl  # value 2
    assert 6 in skl  # value 3
    assert 8 in skl  # value 4
    assert 10 in skl  # value 5
    assert 1 not in skl  # not in list
    assert 3 not in skl  # not in list
    assert 11 not in skl  # not in list


def test_contains_with_identity_key():
    """Test contains with default identity key function."""
    skl = SortedKeyList([10, 20, 30, 40, 50])
    assert 20 in skl
    assert 10 in skl
    assert 50 in skl
    assert 15 not in skl
    assert 25 not in skl