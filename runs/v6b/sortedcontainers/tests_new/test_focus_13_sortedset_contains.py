from sortedcontainers import SortedSet


def test_contains_basic_membership():
    """Test that __contains__ returns True for values that are in the set."""
    ss = SortedSet([1, 2, 3, 4, 5])
    assert 3 in ss


def test_contains_non_membership():
    """Test that __contains__ returns False for values that are not in the set."""
    ss = SortedSet([1, 2, 3, 4, 5])
    assert 10 not in ss


def test_contains_empty_set():
    """Test that __contains__ returns False for any value in an empty set."""
    ss = SortedSet()
    assert 5 not in ss
    assert "hello" not in ss


def test_contains_after_add():
    """Test that __contains__ returns True after adding a value."""
    ss = SortedSet()
    ss.add(42)
    assert 42 in ss
    assert 42 in ss


def test_contains_with_strings():
    """Test that __contains__ works with string values."""
    ss = SortedSet(['apple', 'banana', 'cherry'])
    assert 'banana' in ss
    assert 'date' not in ss


def test_contains_after_update():
    """Test that __contains__ works after update operation."""
    ss = SortedSet()
    ss.update([1, 2, 3, 4, 5])
    assert 3 in ss
    assert 6 not in ss


def test_contains_with_tuple():
    """Test that __contains__ works with tuple values."""
    ss = SortedSet([(1, 2), (3, 4), (5, 6)])
    assert (3, 4) in ss
    assert (7, 8) not in ss