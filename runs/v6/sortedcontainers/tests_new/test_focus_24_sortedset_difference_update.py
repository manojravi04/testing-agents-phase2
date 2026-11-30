from sortedcontainers import SortedSet

def test_difference_update_empty_set():
    """Test difference_update on an empty sorted set."""
    ss = SortedSet()
    ss.difference_update([1, 2, 3])
    assert ss == SortedSet()

def test_difference_update_empty_iterable():
    """Test difference_update with an empty iterable argument."""
    ss = SortedSet([1, 2, 3, 4, 5])
    ss.difference_update([])
    assert ss == SortedSet([1, 2, 3, 4, 5])

def test_difference_update_single_element_set():
    """Test difference_update on a single element set."""
    ss = SortedSet([1])
    ss.difference_update([1])
    assert ss == SortedSet()

def test_difference_update_single_element_result():
    """Test difference_update where result is a single element."""
    ss = SortedSet([1, 2, 3])
    ss.difference_update([2, 3])
    assert ss == SortedSet([1])

def test_difference_update_multiple_iterables():
    """Test difference_update with multiple iterable arguments."""
    ss = SortedSet([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    ss.difference_update([1, 2], [8, 9], [10])
    assert ss == SortedSet([3, 4, 5, 6, 7])

def test_difference_update_boundary_rebuild_path():
    """Test that rebuild path is taken when 4 * len(values) > len(_set)."""
    ss = SortedSet([1, 2, 3, 4])
    ss.difference_update([5, 6])
    assert ss == SortedSet([1, 2, 3, 4])

def test_difference_update_boundary_discard_path():
    """Test that discard path is taken when 4 * len(values) <= len(_set)."""
    ss = SortedSet([1, 2, 3, 4])
    ss.difference_update([5])
    assert ss == SortedSet([1, 2, 3, 4])

def test_difference_update_exact_boundary_condition():
    """Test the exact boundary where 4 * len(values) == len(_set)."""
    ss = SortedSet([1, 2, 3, 4, 5, 6, 7, 8])
    ss.difference_update([9, 10])
    assert ss == SortedSet([1, 2, 3, 4, 5, 6, 7, 8])

def test_difference_update_over_boundary_by_one():
    """Test just over the boundary where 4 * len(values) > len(_set)."""
    ss = SortedSet([1, 2, 3, 4, 5, 6, 7, 8])
    ss.difference_update([9, 10, 11])
    assert ss == SortedSet([1, 2, 3, 4, 5, 6, 7, 8])

def test_difference_update_small_set_rebuild_path():
    """Test that rebuild path is taken for small set when condition is met."""
    ss = SortedSet([1, 2, 3, 4])
    ss.difference_update([5, 6, 7, 8])
    assert ss == SortedSet([1, 2, 3, 4])

def test_difference_update_values_not_in_set():
    """Test difference_update with values that don't exist in the set."""
    ss = SortedSet([1, 2, 3])
    ss.difference_update([4, 5, 6])
    assert ss == SortedSet([1, 2, 3])

def test_difference_update_all_values_removed():
    """Test difference_update that removes all values from the set."""
    ss = SortedSet([1, 2, 3])
    ss.difference_update([1, 2, 3])
    assert ss == SortedSet()

def test_difference_update_with_duplicates_in_iterables():
    """Test difference_update with duplicate values in iterables."""
    ss = SortedSet([1, 2, 3, 4, 5])
    ss.difference_update([2, 2, 3, 3, 5, 5])
    assert ss == SortedSet([1, 4])

def test_difference_update_returns_self():
    """Test that difference_update returns self."""
    ss = SortedSet([1, 2, 3])
    result = ss.difference_update([2])
    assert result is ss

def test_difference_update_chained_operations():
    """Test that difference_update can be chained with other operations."""
    ss = SortedSet([1, 2, 3, 4, 5])
    ss.difference_update([2, 3]).difference_update([4])
    assert ss == SortedSet([1, 5])

def test_difference_update_chained_operations_after_rebuild():
    """Test chained operations after a rebuild path was triggered."""
    ss = SortedSet([1, 2, 3, 4])
    ss.difference_update([5, 6])
    ss.difference_update([7, 8])
    assert ss == SortedSet([1, 2, 3, 4])
