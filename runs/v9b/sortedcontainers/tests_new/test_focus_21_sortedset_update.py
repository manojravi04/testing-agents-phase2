from sortedcontainers import SortedSet


def test_update_basic():
    """Test basic update functionality with a single iterable."""
    ss = SortedSet([1, 2, 3])
    result = ss.update([4, 5])
    assert result is ss
    assert list(ss) == [1, 2, 3, 4, 5]


def test_update_multiple_iterables():
    """Test update with multiple iterables."""
    ss = SortedSet([1, 2])
    result = ss.update([3], [4, 5])
    assert result is ss
    assert list(ss) == [1, 2, 3, 4, 5]


def test_update_empty_iterables():
    """Test update with empty iterables - should not change the set."""
    ss = SortedSet([1, 2, 3])
    result = ss.update([], [])
    assert result is ss
    assert list(ss) == [1, 2, 3]


def test_update_overlapping_values():
    """Test update with overlapping values - duplicates should be removed."""
    ss = SortedSet([1, 2, 3])
    result = ss.update([2, 3, 4])
    assert result is ss
    assert list(ss) == [1, 2, 3, 4]


def test_update_empty_set():
    """Test update on an empty sorted set."""
    ss = SortedSet()
    result = ss.update([1, 2, 3])
    assert result is ss
    assert list(ss) == [1, 2, 3]


def test_update_threshold_small_set():
    """Test update when threshold triggers rebuild (small set, many values).
    
    Condition: 4 * len(values) > len(_set)
    With len(_set)=3 and len(values)=2: 4*2=8 > 3 = True, triggers rebuild
    """
    ss = SortedSet([1, 2])
    # 4 * 2 = 8 > 3 (len of set) -> rebuild path
    result = ss.update([3, 4])
    assert result is ss
    assert list(ss) == [1, 2, 3, 4]


def test_update_threshold_boundary():
    """Test update at threshold boundary.
    
    Condition: 4 * len(values) > len(_set)
    With len(_set)=4 and len(values)=1: 4*1=4 > 4 = False, uses _add path
    With len(_set)=4 and len(values)=2: 4*2=8 > 4 = True, triggers rebuild
    """
    ss = SortedSet([1, 2, 3, 4])
    # 4 * 1 = 4 > 4 = False, uses _add path
    result = ss.update([5])
    assert result is ss
    assert list(ss) == [1, 2, 3, 4, 5]


def test_update_threshold_just_above():
    """Test update just above threshold.
    
    Condition: 4 * len(values) > len(_set)
    With len(_set)=16 and len(values)=5: 4*5=20 > 16 = True, triggers rebuild
    With len(_set)=16 and len(values)=4: 4*4=16 > 16 = False, uses _add path
    """
    ss = SortedSet(range(16))
    # 4 * 5 = 20 > 16 = True, triggers rebuild
    result = ss.update(range(20, 25))
    assert result is ss
    assert list(ss) == list(range(16)) + list(range(20, 25))


def test_update_sorted_order_maintained():
    """Test that sorted order is maintained after update."""
    ss = SortedSet([5, 3, 1])
    result = ss.update([10, 2, 4, 6])
    assert result is ss
    # Values should be in sorted order
    assert list(ss) == [1, 2, 3, 4, 5, 6, 10]


def test_update_with_strings():
    """Test update with string values."""
    ss = SortedSet(['a', 'b'])
    result = ss.update(['c', 'd', 'e'])
    assert result is ss
    assert list(ss) == ['a', 'b', 'c', 'd', 'e']