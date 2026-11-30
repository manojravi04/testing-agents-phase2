from sortedcontainers import SortedSet


def test_count_present():
    """Test that count returns 1 when value is in the set."""
    ss = SortedSet([1, 2, 3])
    assert ss.count(2) == 1


def test_count_absent():
    """Test that count returns 0 when value is not in the set."""
    ss = SortedSet([1, 2, 3])
    assert ss.count(5) == 0


def test_count_empty_set():
    """Test that count returns 0 on empty set."""
    ss = SortedSet()
    assert ss.count(1) == 0


def test_count_after_add():
    """Test that count returns 1 after adding value."""
    ss = SortedSet()
    ss.add(5)
    assert ss.count(5) == 1


def test_count_after_add_nonexistent():
    """Test that count returns 0 for value not added."""
    ss = SortedSet()
    ss.add(5)
    assert ss.count(10) == 0


def test_count_multiple_values():
    """Test that count works correctly for multiple values."""
    ss = SortedSet([1, 5, 10, 15])
    assert ss.count(1) == 1
    assert ss.count(5) == 1
    assert ss.count(10) == 1
    assert ss.count(15) == 1
    assert ss.count(3) == 0


def test_count_with_strings():
    """Test that count works with string values."""
    ss = SortedSet(['a', 'b', 'c'])
    assert ss.count('b') == 1
    assert ss.count('x') == 0


def test_count_with_floats():
    """Test that count works with float values."""
    ss = SortedSet([1.0, 2.5, 3.7])
    assert ss.count(2.5) == 1
    assert ss.count(10.0) == 0