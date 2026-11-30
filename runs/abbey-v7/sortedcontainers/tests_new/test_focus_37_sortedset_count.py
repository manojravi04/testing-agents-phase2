from sortedcontainers import SortedSet


def test_count_value_in_set():
    """Test count returns 1 when value is in the set."""
    ss = SortedSet([1, 2, 3, 4, 5])
    assert ss.count(3) == 1


def test_count_value_not_in_set():
    """Test count returns 0 when value is not in the set."""
    ss = SortedSet([1, 2, 3, 4, 5])
    assert ss.count(6) == 0


def test_count_empty_set():
    """Test count on empty set returns 0."""
    ss = SortedSet()
    assert ss.count(1) == 0


def test_count_after_add():
    """Test count returns 1 after adding value."""
    ss = SortedSet()
    ss.add(42)
    assert ss.count(42) == 1


def test_count_after_update():
    """Test count returns 1 after update with value."""
    ss = SortedSet()
    ss.update([10, 20, 30])
    assert ss.count(20) == 1


def test_count_multiple_values():
    """Test count for multiple different values."""
    ss = SortedSet([1, 2, 3, 4, 5])
    assert ss.count(1) == 1
    assert ss.count(2) == 1
    assert ss.count(3) == 1
    assert ss.count(4) == 1
    assert ss.count(5) == 1
    assert ss.count(0) == 0
    assert ss.count(6) == 0


def test_count_with_strings():
    """Test count with string values."""
    ss = SortedSet(['a', 'b', 'c'])
    assert ss.count('b') == 1
    assert ss.count('d') == 0


def test_count_with_duplicates_not_allowed():
    """Test that count is at most 1 for a set (duplicates not allowed)."""
    ss = SortedSet([1, 1, 2, 2, 3])  # Duplicates are removed in a set
    assert ss.count(1) == 1
    assert ss.count(2) == 1
    assert ss.count(3) == 1
    assert ss.count(0) == 0