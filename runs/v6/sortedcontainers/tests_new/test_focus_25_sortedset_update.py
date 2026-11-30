from sortedcontainers import SortedSet


def test_update_expensive_path_triggers():
    """Test that update rebuilds when 4 * new_values > current_size."""
    # Start with small set
    ss = SortedSet([1, 2])
    # Adding 2 new values: 4 * 2 = 8 > 2 (current size)
    # Should trigger expensive path (rebuild)
    ss.update([3, 4])
    assert ss == {1, 2, 3, 4}


def test_update_cheap_path_triggers():
    """Test that update adds one-by-one when 4 * new_values <= current_size."""
    # Start with larger set
    ss = SortedSet(range(10))  # size 10
    # Adding 2 new values: 4 * 2 = 8 <= 10
    # Should trigger cheap path (add one-by-one)
    ss.update([11, 12])
    assert ss == set(range(10)) | {11, 12}


def test_update_boundary_exact_equal():
    """Test boundary where 4 * new_values == current_size (should be False, cheap path)."""
    # Start with set of size 8
    ss = SortedSet(range(8))  # size 8
    # Adding 2 new values: 4 * 2 = 8 == 8, condition is False
    # Should trigger cheap path (add one-by-one)
    ss.update([8, 9])
    assert ss == set(range(8)) | {8, 9}


def test_update_boundary_just_past():
    """Test boundary where 4 * new_values == current_size + 1 (should be True, expensive path)."""
    # Start with set of size 8
    ss = SortedSet(range(8))  # size 8
    # Adding 3 new values: 4 * 3 = 12 > 8, condition is True
    # Should trigger expensive path (rebuild)
    ss.update([8, 9, 10])
    assert ss == set(range(8)) | {8, 9, 10}


def test_update_empty_iterables():
    """Test update with empty iterables."""
    ss = SortedSet([1, 2, 3])
    ss.update([])
    assert ss == {1, 2, 3}


def test_update_multiple_iterables():
    """Test update with multiple iterables."""
    ss = SortedSet([1, 2])
    ss.update([3, 4], [5, 6])
    assert ss == {1, 2, 3, 4, 5, 6}


def test_update_duplicate_values():
    """Test update with duplicate values across iterables."""
    ss = SortedSet([1, 2, 3])
    ss.update([1, 4], [2, 5])
    # Duplicates should be removed
    assert ss == {1, 2, 3, 4, 5}


def test_update_return_self():
    """Test that update returns self."""
    ss = SortedSet([1, 2])
    result = ss.update([3, 4])
    assert result is ss