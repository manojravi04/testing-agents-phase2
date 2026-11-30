from sortedcontainers import SortedSet


def test_count_value_in_set():
    """Count should return 1 when value is in the set."""
    ss = SortedSet([1, 2, 3, 4, 5])
    # 3 is in the set, so count should be 1
    assert ss.count(3) == 1


def test_count_value_not_in_set():
    """Count should return 0 when value is not in the set."""
    ss = SortedSet([1, 2, 3, 4, 5])
    # 10 is not in the set, so count should be 0
    assert ss.count(10) == 0


def test_count_empty_set():
    """Count should return 0 for any value in an empty set."""
    ss = SortedSet()
    # Empty set contains no values, so count should be 0
    assert ss.count(1) == 0
    assert ss.count('a') == 0


def test_count_after_add():
    """Count should return 1 after adding a value."""
    ss = SortedSet()
    ss.add(5)
    # 5 was added, so count should be 1
    assert ss.count(5) == 1


def test_count_after_remove():
    """Count should return 0 after removing a value."""
    ss = SortedSet([1, 2, 3])
    ss.remove(2)
    # 2 was removed, so count should be 0
    assert ss.count(2) == 0


def test_count_after_update():
    """Count should return 1 after updating with a new value."""
    ss = SortedSet([1, 2, 3])
    ss.update([4, 5])
    # 4 and 5 were added, so count should be 1
    assert ss.count(4) == 1
    assert ss.count(5) == 1


def test_count_with_strings():
    """Count should work correctly with string values."""
    ss = SortedSet(['a', 'b', 'c'])
    # 'b' is in the set, so count should be 1
    assert ss.count('b') == 1
    # 'x' is not in the set, so count should be 0
    assert ss.count('x') == 0


def test_count_duplicate_values():
    """Count should return 1 even if same value added multiple times."""
    ss = SortedSet()
    ss.add(1)
    ss.add(1)  # Adding duplicate should not change the set
    # Since it's a set, 1 appears only once, so count should be 1
    assert ss.count(1) == 1