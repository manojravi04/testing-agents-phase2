from sortedcontainers import SortedSet


def test_contains_true_when_in():
    """Test that __contains__ returns True when value is in the set."""
    ss = SortedSet([1, 2, 3, 4, 5])
    assert 3 in ss


def test_contains_false_when_not_in():
    """Test that __contains__ returns False when value is not in the set."""
    ss = SortedSet([1, 2, 3, 4, 5])
    assert 10 not in ss


def test_contains_empty_set():
    """Test that __contains__ returns False for empty set."""
    ss = SortedSet()
    assert 1 not in ss
    assert "a" not in ss


def test_contains_single_element():
    """Test that __contains__ works with single element set."""
    ss = SortedSet([42])
    assert 42 in ss
    assert 0 not in ss
    assert 100 not in ss


def test_contains_after_add():
    """Test that __contains__ returns True after adding element."""
    ss = SortedSet()
    ss.add(5)
    assert 5 in ss
    assert 5 not in ss  # This would fail if bug exists


def test_contains_after_remove():
    """Test that __contains__ returns False after removing element."""
    ss = SortedSet([1, 2, 3, 4, 5])
    ss.remove(3)
    assert 3 not in ss
    assert 1 in ss
    assert 5 in ss


def test_contains_with_strings():
    """Test that __contains__ works with string values."""
    ss = SortedSet(['apple', 'banana', 'cherry'])
    assert 'banana' in ss
    assert 'date' not in ss


def test_contains_with_duplicates():
    """Test that __contains__ works correctly with duplicate values in initial data."""
    ss = SortedSet([1, 2, 2, 3, 3, 3, 4])
    assert 2 in ss
    assert 3 in ss
    assert 5 not in ss