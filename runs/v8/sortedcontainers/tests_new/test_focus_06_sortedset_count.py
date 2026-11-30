from sortedcontainers import SortedSet


def test_count_value_exists():
    """Test that count returns 1 when value exists in sorted set."""
    ss = SortedSet([1, 2, 3, 4, 5])
    # Value 3 exists in the set, count should be 1
    assert ss.count(3) == 1


def test_count_value_not_exists():
    """Test that count returns 0 when value does not exist in sorted set."""
    ss = SortedSet([1, 2, 3, 4, 5])
    # Value 10 does not exist in the set, count should be 0
    assert ss.count(10) == 0


def test_count_empty_set():
    """Test that count returns 0 on empty sorted set."""
    ss = SortedSet()
    # Empty set, no values exist, count should be 0
    assert ss.count(1) == 0


def test_count_single_element():
    """Test count on sorted set with single element."""
    ss = SortedSet([42])
    # Element 42 exists, count should be 1
    assert ss.count(42) == 1
    # Element 43 does not exist, count should be 0
    assert ss.count(43) == 0


def test_count_after_add():
    """Test that count works correctly after adding values."""
    ss = SortedSet()
    # Initially empty, count should be 0
    assert ss.count(1) == 0
    # Add value 1
    ss.add(1)
    # Now value 1 exists, count should be 1
    assert ss.count(1) == 1
    # Value 2 still doesn't exist, count should be 0
    assert ss.count(2) == 0


def test_count_after_update():
    """Test that count works correctly after update operation."""
    ss = SortedSet([1, 2, 3])
    # Update with new value 4
    ss.update([4, 5, 6])
    # Value 4 now exists, count should be 1
    assert ss.count(4) == 1
    # Value 1 still exists, count should be 1
    assert ss.count(1) == 1
    # Value 100 doesn't exist, count should be 0
    assert ss.count(100) == 0


def test_count_after_remove():
    """Test that count works correctly after removing values."""
    ss = SortedSet([1, 2, 3, 4, 5])
    # Value 3 exists, count should be 1
    assert ss.count(3) == 1
    # Remove value 3
    ss.remove(3)
    # Value 3 no longer exists, count should be 0
    assert ss.count(3) == 0
    # Value 1 still exists, count should be 1
    assert ss.count(1) == 1


def test_count_after_discard():
    """Test that count works correctly after discarding values."""
    ss = SortedSet([1, 2, 3, 4, 5])
    # Value 5 exists, count should be 1
    assert ss.count(5) == 1
    # Discard value 5
    ss.discard(5)
    # Value 5 no longer exists, count should be 0
    assert ss.count(5) == 0
    # Value 1 still exists, count should be 1
    assert ss.count(1) == 1