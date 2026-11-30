from sortedcontainers import SortedSet


def test_update_small_values_vs_set():
    """Test update when 4 * len(values) is well below len(_set).
    
    Existing set has 100 items, adding 10 values: 4 * 10 = 40 < 100.
    Should use the else branch (add one by one).
    """
    ss = SortedSet(range(100))
    ss.update(range(10))
    assert len(ss) == 110
    assert ss[0] == 0
    assert ss[-1] == 109


def test_update_values_at_boundary_equal():
    """Test update when 4 * len(values) equals len(_set).
    
    Existing set has 20 items, adding 5 values: 4 * 5 = 20 == 20.
    This is the exact boundary where > becomes false.
    """
    ss = SortedSet(range(20))
    ss.update(range(5))
    # 4 * 5 = 20, which is NOT > 20, so else branch is taken
    assert len(ss) == 25
    assert ss[0] == 0
    assert ss[-1] == 24


def test_update_values_just_above_boundary():
    """Test update when 4 * len(values) is just above len(_set).
    
    Existing set has 20 items, adding 6 values: 4 * 6 = 24 > 20.
    This should trigger the if branch (rebuild list).
    """
    ss = SortedSet(range(20))
    ss.update(range(6))
    # 4 * 6 = 24 > 20, so if branch is taken
    assert len(ss) == 26
    assert ss[0] == 0
    assert ss[-1] == 25


def test_update_values_just_below_boundary():
    """Test update when 4 * len(values) is just below len(_set).
    
    Existing set has 16 items, adding 4 values: 4 * 4 = 16 < 16 is false.
    Wait, 16 == 16, so not >. Let me use 15 items.
    Existing set has 15 items, adding 4 values: 4 * 4 = 16 > 15.
    """
    ss = SortedSet(range(15))
    ss.update(range(4))
    # 4 * 4 = 16 > 15, so if branch is taken
    assert len(ss) == 19
    assert ss[0] == 0
    assert ss[-1] == 18


def test_update_with_duplicates():
    """Test update preserves sorted order with duplicate values.
    
    According to docstring, update adds values from iterables.
    SortedSet should maintain sorted order and remove duplicates.
    """
    ss = SortedSet([5, 3, 1])
    ss.update([2, 4, 5, 6])
    # Expected: {1, 2, 3, 4, 5, 6}
    assert len(ss) == 6
    assert ss[0] == 1
    assert ss[-1] == 6


def test_update_empty_iterable():
    """Test update with empty iterable does not change set.
    
    Adding no values should not change the set.
    """
    ss = SortedSet([1, 2, 3])
    ss.update([])
    assert len(ss) == 3
    assert list(ss) == [1, 2, 3]


def test_update_multiple_iterables():
    """Test update with multiple iterable arguments.
    
    Docstring shows update([4, 5, 6, 7]) works.
    Should work with multiple iterables too.
    """
    ss = SortedSet([1, 2, 3])
    ss.update([4, 5], [6, 7])
    # Expected: {1, 2, 3, 4, 5, 6, 7}
    assert len(ss) == 7
    assert ss[0] == 1
    assert ss[-1] == 7


def test_update_with_reversed_order():
    """Test update maintains sorted order even with reversed input.
    
    Adding values in reverse order should still produce sorted result.
    """
    ss = SortedSet([1, 2, 3])
    ss.update([7, 6, 5, 4])
    # Expected: {1, 2, 3, 4, 5, 6, 7}
    assert len(ss) == 7
    assert ss[0] == 1
    assert ss[-1] == 7