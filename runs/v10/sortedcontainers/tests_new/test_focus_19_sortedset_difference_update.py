from sortedcontainers import SortedSet

def test_difference_update_boundary_exact():
    """Test boundary case where 4 * len(values) == len(_set)."""
    ss = SortedSet(range(100))
    values_to_remove = set(range(25))
    result = ss.difference_update(values_to_remove)
    assert result is ss
    assert len(ss) == 75
    assert list(ss) == list(range(25, 100))

def test_difference_update_just_inside_boundary():
    """Test case just inside the boundary (4*len(values) > len(_set))."""
    ss = SortedSet(range(100))
    values_to_remove = set(range(26))
    result = ss.difference_update(values_to_remove)
    assert result is ss
    assert len(ss) == 74
    assert list(ss) == list(range(26, 100))

def test_difference_update_just_outside_boundary():
    """Test case just outside the boundary (4*len(values) <= len(_set))."""
    ss = SortedSet(range(100))
    values_to_remove = set(range(24))
    result = ss.difference_update(values_to_remove)
    assert result is ss
    assert len(ss) == 76
    assert list(ss) == list(range(24, 100))

def test_difference_update_empty_set():
    """Test difference_update on an empty set."""
    ss = SortedSet()
    values_to_remove = set([1, 2, 3])
    result = ss.difference_update(values_to_remove)
    assert result is ss
    assert len(ss) == 0

def test_difference_update_remove_all():
    """Test difference_update that removes all elements."""
    ss = SortedSet(range(10))
    values_to_remove = set(range(10))
    result = ss.difference_update(values_to_remove)
    assert result is ss
    assert len(ss) == 0
    assert list(ss) == []

def test_difference_update_remove_none():
    """Test difference_update that removes nothing."""
    ss = SortedSet(range(10))
    values_to_remove = set([100, 200, 300])
    result = ss.difference_update(values_to_remove)
    assert result is ss
    assert len(ss) == 10
    assert list(ss) == list(range(10))

def test_difference_update_preserves_order():
    """Test that difference_update maintains sorted order."""
    ss = SortedSet([5, 3, 1, 9, 7, 2, 8, 4, 6, 10])
    values_to_remove = {3, 6, 9}
    result = ss.difference_update(values_to_remove)
    assert result is ss
    assert len(ss) == 7
    assert list(ss) == [1, 2, 4, 5, 7, 8, 10]
    assert list(ss) == sorted(list(ss))

def test_difference_update_with_large_set():
    """Test difference_update with a large set to exercise the optimization."""
    ss = SortedSet(range(1000))
    values_to_remove = set(range(250))
    result = ss.difference_update(values_to_remove)
    assert result is ss
    assert len(ss) == 750
    assert list(ss) == list(range(250, 1000))

def test_difference_update_return_value():
    """Test that difference_update returns self."""
    ss = SortedSet([1, 2, 3])
    result = ss.difference_update([1])
    assert result is ss
    assert result == SortedSet([2, 3])
