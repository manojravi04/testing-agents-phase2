from sortedcontainers import SortedSet


def test_difference_update_small_set_rebuild_path():
    """Test rebuild path when removing many values from a large set.
    
    When 4 * len(values) > len(_set), the code rebuilds from scratch.
    This test ensures the rebuild happens and results are correct.
    """
    # Create a large set
    ss = SortedSet(range(100))
    # Remove many values - should trigger rebuild path
    # 4 * 50 = 200 > 100, so rebuild
    result = ss.difference_update(range(50))
    assert result is ss
    assert len(ss) == 50
    assert list(ss) == list(range(50, 100))


def test_difference_update_small_set_discard_path():
    """Test discard path when removing few values from a large set.
    
    When 4 * len(values) <= len(_set), the code discards one by one.
    This test ensures discard path works correctly.
    """
    # Create a large set
    ss = SortedSet(range(100))
    # Remove few values - should trigger discard path
    # 4 * 10 = 40 <= 100, so discard
    result = ss.difference_update([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    assert result is ss
    assert len(ss) == 90
    assert list(ss) == list(range(11, 100))


def test_difference_update_boundary_rebuild():
    """Test at the boundary where rebuild should be triggered.
    
    When 4 * len(values) == len(_set) + 1, rebuild should happen.
    """
    # Create a set of size 100
    ss = SortedSet(range(100))
    # Remove 26 values: 4 * 26 = 104 > 100, rebuild
    result = ss.difference_update(range(26))
    assert result is ss
    assert len(ss) == 74
    assert list(ss) == list(range(26, 100))


def test_difference_update_boundary_no_rebuild():
    """Test at the boundary where discard should be used.
    
    When 4 * len(values) == len(_set), discard should happen.
    """
    # Create a set of size 100
    ss = SortedSet(range(100))
    # Remove 25 values: 4 * 25 = 100, not > 100, so discard
    result = ss.difference_update(range(25))
    assert result is ss
    assert len(ss) == 75
    assert list(ss) == list(range(25, 100))


def test_difference_update_empty_set():
    """Test difference_update on an empty set.
    
    Should handle empty set correctly.
    """
    ss = SortedSet()
    result = ss.difference_update([1, 2, 3])
    assert result is ss
    assert len(ss) == 0


def test_difference_update_remove_all():
    """Test removing all values from the set.
    
    Should result in empty set.
    """
    ss = SortedSet([1, 2, 3, 4, 5])
    result = ss.difference_update([1, 2, 3, 4, 5])
    assert result is ss
    assert len(ss) == 0
    assert list(ss) == []


def test_difference_update_remove_nonexistent():
    """Test removing values that don't exist in the set.
    
    Should not raise an error and set should remain unchanged.
    """
    ss = SortedSet([1, 2, 3, 4, 5])
    result = ss.difference_update([6, 7, 8])
    assert result is ss
    assert len(ss) == 5
    assert list(ss) == [1, 2, 3, 4, 5]


def test_difference_update_multiple_iterables():
    """Test difference_update with multiple iterables.
    
    Should handle multiple iterables correctly.
    """
    ss = SortedSet([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    result = ss.difference_update([1, 2, 3], [7, 8, 9])
    assert result is ss
    assert len(ss) == 4
    assert list(ss) == [4, 5, 6, 10]


def test_difference_update_single_value():
    """Test difference_update with a single value.
    
    Should work correctly for single value removal.
    """
    ss = SortedSet([1, 2, 3, 4, 5])
    result = ss.difference_update([3])
    assert result is ss
    assert len(ss) == 4
    assert list(ss) == [1, 2, 4, 5]


def test_difference_update_after_operations():
    """Test difference_update after other operations.
    
    Should work correctly after add operations.
    """
    ss = SortedSet([1, 2, 3, 4, 5])
    ss.add(6)
    ss.add(7)
    result = ss.difference_update([3, 4])
    assert result is ss
    assert len(ss) == 5
    assert list(ss) == [1, 2, 5, 6, 7]


def test_difference_update_large_set_small_removal():
    """Test with very large set and small removal.
    
    Should use discard path.
    """
    ss = SortedSet(range(10000))
    # 4 * 100 = 400 <= 10000, discard path
    result = ss.difference_update(range(100))
    assert result is ss
    assert len(ss) == 9900
    assert list(ss) == list(range(100, 10000))