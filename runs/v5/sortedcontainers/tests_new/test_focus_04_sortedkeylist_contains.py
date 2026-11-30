from sortedcontainers import SortedKeyList


def test_contains_empty_list():
    """Test that __contains__ returns False for empty list."""
    skl = SortedKeyList()
    assert 1 not in skl


def test_contains_single_element():
    """Test that __contains__ works for single element list."""
    skl = SortedKeyList([5])
    assert 5 in skl
    assert 3 not in skl


def test_contains_with_key_function():
    """Test __contains__ with a key function (from docstring example)."""
    from operator import neg
    skl = SortedKeyList([1, 2, 3, 4, 5], key=neg)
    assert 3 in skl
    assert 7 not in skl


def test_contains_with_duplicates_same_key():
    """Test __contains__ when multiple values have same key (triggers pos += 1)."""
    # Using modulo key: 3, 13, 23 all have key 3
    skl = SortedKeyList([3, 13, 23], key=lambda x: x % 10)
    assert 3 in skl
    assert 13 in skl
    assert 23 in skl
    assert 4 not in skl


def test_contains_key_at_start_of_sublist():
    """Test when key is at the beginning of a sublist."""
    # Create list where key is at start
    skl = SortedKeyList([1, 11, 21], key=lambda x: x % 10)
    assert 1 in skl
    assert 11 in skl
    assert 21 in skl


def test_contains_key_past_last_sublist():
    """Test __contains__ when key is past all sublists."""
    skl = SortedKeyList([1, 2, 3], key=lambda x: x)
    assert 5 not in skl
    assert 0 not in skl


def test_contains_key_between_sublists():
    """Test __contains__ with key between existing keys."""
    skl = SortedKeyList([1, 5, 10], key=lambda x: x)
    assert 3 not in skl
    assert 7 not in skl


def test_contains_large_list_with_key_function():
    """Test __contains__ on larger list with key function."""
    skl = SortedKeyList(range(100), key=lambda x: x % 10)
    # Values with key 5: 5, 15, 25, ..., 95
    for val in range(5, 100, 10):
        assert val in skl
    for val in range(0, 100):
        if val % 10 == 5:
            assert val in skl
        else:
            assert val % 10 not in 5