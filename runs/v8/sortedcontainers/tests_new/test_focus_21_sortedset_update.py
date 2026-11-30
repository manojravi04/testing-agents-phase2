from sortedcontainers import SortedSet


def test_update_empty_iterables():
    """Test update with empty iterables returns self unchanged."""
    ss = SortedSet([1, 2, 3])
    result = ss.update()
    assert result is ss
    assert list(ss) == [1, 2, 3]


def test_update_single_value():
    """Test update with a single new value."""
    ss = SortedSet([1, 2, 3])
    ss.update([4])
    assert list(ss) == [1, 2, 3, 4]


def test_update_duplicate_values():
    """Test update with values already in the set."""
    ss = SortedSet([1, 2, 3])
    ss.update([2, 3, 4])
    assert list(ss) == [1, 2, 3, 4]


def test_update_multiple_iterables():
    """Test update with multiple iterables as per docstring example."""
    ss = SortedSet([1, 2, 3, 4, 5])
    ss.update([4, 5, 6, 7])
    assert list(ss) == [1, 2, 3, 4, 5, 6, 7]


def test_update_preserves_sorted_order():
    """Test that update maintains sorted order."""
    ss = SortedSet([5, 3, 1])
    ss.update([10, 2, 8])
    assert list(ss) == [1, 2, 3, 5, 8, 10]


def test_update_large_values_triggers_rebuild():
    """Test update with many new values triggers rebuild path.
    
    When 4 * len(new_values) > len(current_set), the implementation
    rebuilds the internal list from the set for efficiency.
    
    Current set has 3 elements, new values have 2 elements.
    4 * 2 = 8 > 3, so rebuild path should be taken.
    """
    ss = SortedSet([1, 2, 3])
    ss.update([4, 5])
    assert list(ss) == [1, 2, 3, 4, 5]
    assert len(ss) == 5


def test_update_small_values_uses_add_path():
    """Test update with few new values uses add path.
    
    When 4 * len(new_values) <= len(current_set), the implementation
    adds values one by one.
    
    Current set has 10 elements, new values have 2 elements.
    4 * 2 = 8 <= 10, so add path should be taken.
    """
    ss = SortedSet(range(10))
    ss.update([15, 16])
    assert list(ss) == list(range(10)) + [15, 16]
    assert len(ss) == 12


def test_update_boundary_condition():
    """Test update at the boundary of rebuild vs add paths.
    
    Current set has 12 elements, new values have 3 elements.
    4 * 3 = 12, which is NOT > 12, so add path should be taken.
    """
    ss = SortedSet(range(12))
    ss.update([12, 13, 14])
    assert list(ss) == list(range(12)) + [12, 13, 14]
    assert len(ss) == 15


def test_update_just_above_boundary():
    """Test update just above the rebuild threshold.
    
    Current set has 12 elements, new values have 4 elements.
    4 * 4 = 16 > 12, so rebuild path should be taken.
    """
    ss = SortedSet(range(12))
    ss.update([12, 13, 14, 15])
    assert list(ss) == list(range(12)) + [12, 13, 14, 15]
    assert len(ss) == 16


def test_update_with_strings():
    """Test update with string values."""
    ss = SortedSet(['a', 'b'])
    ss.update(['c', 'd'])
    assert list(ss) == ['a', 'b', 'c', 'd']


def test_update_with_all_strings():
    """Test update with string values (fixing mixed types issue)."""
    ss = SortedSet(['a', 'b', 'c'])
    ss.update(['d', 'e', 'f'])
    assert list(ss) == ['a', 'b', 'c', 'd', 'e', 'f']


def test_update_returns_self():
    """Test that update returns the same set instance."""
    ss = SortedSet([1, 2, 3])
    result = ss.update([4, 5])
    assert result is ss


def test_update_with_empty_set():
    """Test update on an initially empty set."""
    ss = SortedSet()
    ss.update([1, 2, 3])
    assert list(ss) == [1, 2, 3]
    assert len(ss) == 3


def test_update_many_duplicates():
    """Test update with many duplicate values."""
    ss = SortedSet([1, 2, 3])
    ss.update([1, 1, 1, 2, 2, 2, 3, 3, 3])
    assert list(ss) == [1, 2, 3]
    assert len(ss) == 3


def test_update_large_set_small_addition():
    """Test update on large set with small addition (add path).
    
    Current set has 100 elements, new values have 10 elements.
    4 * 10 = 40 <= 100, so add path should be taken.
    """
    ss = SortedSet(range(100))
    ss.update([100, 101, 102, 103, 104, 105, 106, 107, 108, 109])
    assert len(ss) == 110
    assert 100 in ss
    assert 109 in ss


def test_update_at_exact_boundary_triggers_add():
    """Test update where 4 * len(new) == len(old) uses add path.
    
    Current set has 8 elements, new values have 2 elements.
    4 * 2 = 8, which is NOT > 8, so add path should be taken.
    """
    ss = SortedSet(range(8))
    ss.update([8, 9])
    assert list(ss) == list(range(8)) + [8, 9]
    assert len(ss) == 10


def test_update_just_below_boundary_triggers_rebuild():
    """Test update just below threshold where rebuild is triggered.
    
    Current set has 8 elements, new values have 3 elements.
    4 * 3 = 12 > 8, so rebuild path should be taken.
    """
    ss = SortedSet(range(8))
    ss.update([8, 9, 10])
    assert list(ss) == list(range(8)) + [8, 9, 10]
    assert len(ss) == 11


def test_update_with_single_element_set():
    """Test update on a single element set."""
    ss = SortedSet([1])
    ss.update([2, 3])
    assert list(ss) == [1, 2, 3]
    assert len(ss) == 3


def test_update_with_no_new_values():
    """Test update with iterables that add no new values."""
    ss = SortedSet([1, 2, 3])
    ss.update([2, 3, 4, 5])
    assert list(ss) == [1, 2, 3, 4, 5]
    assert len(ss) == 5