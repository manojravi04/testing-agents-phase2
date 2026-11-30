from sortedcontainers import SortedSet


def test_contains_true():
    """Test that __contains__ returns True when value is in the set."""
    ss = SortedSet([1, 2, 3, 4, 5])
    # 3 is in the set, so __contains__ should return True
    assert 3 in ss is True


def test_contains_false():
    """Test that __contains__ returns False when value is not in the set."""
    ss = SortedSet([1, 2, 3, 4, 5])
    # 6 is not in the set, so __contains__ should return False
    assert 6 in ss is False


def test_contains_empty_set():
    """Test that __contains__ returns False for any value in an empty set."""
    ss = SortedSet()
    # Empty set contains no values, so any value should return False
    assert 1 in ss is False
    assert "a" in ss is False


def test_contains_single_element():
    """Test that __contains__ works correctly with a single element set."""
    ss = SortedSet([42])
    # 42 is the only element, so it should be found
    assert 42 in ss is True
    # 43 is not in the set
    assert 43 in ss is False


def test_contains_after_add():
    """Test that __contains__ returns True after adding a value."""
    ss = SortedSet()
    ss.add(10)
    # After adding 10, it should be in the set
    assert 10 in ss is True


def test_contains_after_remove():
    """Test that __contains__ returns False after removing a value."""
    ss = SortedSet([1, 2, 3])
    ss.remove(2)
    # After removing 2, it should not be in the set
    assert 2 in ss is False
    # Other values should still be in the set
    assert 1 in ss is True
    assert 3 in ss is True


def test_contains_with_strings():
    """Test that __contains__ works with string values."""
    ss = SortedSet(['apple', 'banana', 'cherry'])
    # 'banana' is in the set
    assert 'banana' in ss is True
    # 'date' is not in the set
    assert 'date' in ss is False


def test_contains_with_duplicates():
    """Test that __contains__ works correctly when set has duplicate values added."""
    ss = SortedSet()
    ss.add(5)
    ss.add(5)  # Adding duplicate should not change membership
    ss.add(5)
    # 5 should still be in the set
    assert 5 in ss is True
    # 6 should not be in the set
    assert 6 in ss is False