from sortedcontainers import SortedSet


def test_update_basic():
    """Test basic update functionality maintains sorted order."""
    ss = SortedSet([1, 2, 3])
    ss.update([4, 5, 6])
    assert list(ss) == [1, 2, 3, 4, 5, 6]


def test_update_with_duplicates():
    """Test update handles duplicate values correctly (set behavior)."""
    ss = SortedSet([1, 2, 3])
    ss.update([2, 3, 4, 5])
    # 2 and 3 already exist, should only add 4 and 5
    assert list(ss) == [1, 2, 3, 4, 5]


def test_update_empty_iterable():
    """Test update with empty iterable does not change set."""
    ss = SortedSet([1, 2, 3])
    ss.update([])
    assert list(ss) == [1, 2, 3]


def test_update_multiple_iterables():
    """Test update with multiple iterables."""
    ss = SortedSet([1, 2, 3])
    ss.update([4, 5], [6, 7])
    assert list(ss) == [1, 2, 3, 4, 5, 6, 7]


def test_update_small_set_triggers_rebuild():
    """Test that small initial set with new values triggers rebuild path.
    
    When 4 * len(values) > len(_set), rebuild happens.
    With len(_set)=3 and len(values)=1: 4*1=4 > 3, rebuild occurs.
    """
    ss = SortedSet([1, 2, 3])
    ss.update([4])
    assert list(ss) == [1, 2, 3, 4]


def test_update_large_set_no_rebuild():
    """Test that large set with few new values uses incremental add path.
    
    When 4 * len(values) <= len(_set), incremental add happens.
    With len(_set)=10 and len(values)=2: 4*2=8 <= 10, no rebuild.
    """
    ss = SortedSet(range(10))
    ss.update([11, 12])
    assert list(ss) == list(range(10)) + [11, 12]


def test_update_boundary_exact_no_rebuild():
    """Test update at exact boundary where 4 * len(values) == len(_set).
    
    The condition is 4 * len(values) > len(_set).
    At len(_set)=4 and len(values)=1: 4*1=4 is NOT > 4, so no rebuild.
    """
    ss = SortedSet([1, 2, 3, 4])
    ss.update([5])
    assert list(ss) == [1, 2, 3, 4, 5]


def test_update_boundary_rebuild():
    """Test update just past boundary where rebuild is triggered.
    
    The condition is 4 * len(values) > len(_set).
    With len(_set)=3 and len(values)=1: 4*1=4 > 3, rebuild occurs.
    """
    ss = SortedSet([1, 2, 3])
    ss.update([4, 5, 6])
    assert list(ss) == [1, 2, 3, 4, 5, 6]


def test_update_returns_self():
    """Test that update returns itself as documented."""
    ss = SortedSet([1, 2, 3])
    result = ss.update([4, 5, 6])
    assert result is ss


def test_update_with_strings():
    """Test update works with string values."""
    ss = SortedSet(['a', 'b'])
    ss.update(['c', 'd'])
    assert list(ss) == ['a', 'b', 'c', 'd']


def test_update_boundary_one_element_set():
    """Test update with single element set triggers rebuild.
    
    With len(_set)=1 and len(values)=1: 4*1=4 > 1, rebuild occurs.
    This tests the threshold where rebuild is triggered for very small sets.
    """
    ss = SortedSet([1])
    ss.update([2, 3, 4, 5])
    assert list(ss) == [1, 2, 3, 4, 5]


def test_update_from_docstring_example():
    """Test the example from the docstring."""
    ss = SortedSet([1, 2, 3, 4, 5])
    ss.update([4, 5, 6, 7])
    assert list(ss) == [1, 2, 3, 4, 5, 6, 7]


def test_update_boundary_two_element_set():
    """Test update with two element set at boundary.
    
    With len(_set)=2 and len(values)=1: 4*1=4 > 2, rebuild occurs.
    This tests rebuild is triggered for len(_set)=2.
    """
    ss = SortedSet([1, 2])
    ss.update([3])
    assert list(ss) == [1, 2, 3]