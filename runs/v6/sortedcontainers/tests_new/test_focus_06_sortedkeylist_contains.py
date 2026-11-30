from sortedcontainers import SortedKeyList


def test_contains_with_key_function():
    """Test that __contains__ works with a key function."""
    skl = SortedKeyList([1, 2, 3, 4, 5], key=lambda x: -x)
    assert 3 in skl  # -3 is in [-5, -4, -3, -2, -1]


def test_contains_empty_list():
    """Test __contains__ on an empty sorted-key list."""
    skl = SortedKeyList()
    assert 5 not in skl


def test_contains_value_not_in_list():
    """Test __contains__ returns False for values not in the list."""
    skl = SortedKeyList([1, 2, 3], key=lambda x: x)
    assert 5 not in skl


def test_contains_with_multiple_values_same_key():
    """Test __contains__ when multiple values map to same key."""
    skl = SortedKeyList([5, 6, 7], key=lambda x: x % 10)
    # All values have key 5, 6, 7 (different keys)
    assert 5 in skl
    assert 6 in skl
    assert 7 in skl
    assert 8 not in skl


def test_contains_with_key_function_multiple_buckets():
    """Test __contains__ with key function creating multiple buckets."""
    skl = SortedKeyList([1, 11, 21, 2, 12, 22], key=lambda x: x % 10)
    # Keys: 1, 1, 1, 2, 2, 2 (grouped by modulo 10)
    assert 1 in skl
    assert 11 in skl
    assert 21 in skl
    assert 2 in skl
    assert 12 in skl
    assert 22 in skl
    assert 3 not in skl


def test_contains_value_at_end_of_list():
    """Test __contains__ for value at the end of sorted list."""
    skl = SortedKeyList([1, 2, 3, 4, 5], key=lambda x: x)
    assert 5 in skl


def test_contains_value_at_start_of_list():
    """Test __contains__ for value at the start of sorted list."""
    skl = SortedKeyList([1, 2, 3, 4, 5], key=lambda x: x)
    assert 1 in skl


def test_contains_with_decreasing_key():
    """Test __contains__ with key function that reverses order."""
    from operator import neg
    skl = SortedKeyList([1, 2, 3, 4, 5], key=neg)
    # Sorted by neg: [-5, -4, -3, -2, -1]
    assert 3 in skl  # key=-3
    assert 1 in skl  # key=-1
    assert 5 in skl  # key=-5
    assert 0 not in skl  # key=0, not in list