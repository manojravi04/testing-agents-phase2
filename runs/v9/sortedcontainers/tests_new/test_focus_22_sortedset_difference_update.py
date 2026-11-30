from sortedcontainers import SortedSet

def test_difference_update_basic():
    """Basic difference_update removes values from the set."""
    ss = SortedSet([1, 2, 3, 4, 5])
    result = ss.difference_update([4, 5, 6, 7])
    assert result is ss
    assert list(ss) == [1, 2, 3]

def test_difference_update_empty_set():
    """difference_update on empty set returns itself unchanged."""
    ss = SortedSet()
    result = ss.difference_update([1, 2, 3])
    assert result is ss
    assert len(ss) == 0

def test_difference_update_empty_iterable():
    """difference_update with empty iterable returns set unchanged."""
    ss = SortedSet([1, 2, 3, 4, 5])
    result = ss.difference_update([])
    assert result is ss
    assert list(ss) == [1, 2, 3, 4, 5]

def test_difference_update_all_values():
    """difference_update removes all values from set."""
    ss = SortedSet([1, 2, 3, 4, 5])
    result = ss.difference_update([1, 2, 3, 4, 5, 6, 7])
    assert result is ss
    assert len(ss) == 0

def test_difference_update_boundary_small_set():
    """Test boundary condition: small set with few values to remove."""
    ss = SortedSet([1, 2, 3, 4])
    result = ss.difference_update([1])
    assert result is ss
    assert list(ss) == [2, 3, 4]

def test_difference_update_boundary_exact_threshold():
    """Test boundary: when 4 * len(values) == len(_set), uses iterative removal."""
    ss = SortedSet([1, 2, 3, 4, 5, 6, 7, 8])
    result = ss.difference_update([1, 2])
    assert result is ss
    assert list(ss) == [3, 4, 5, 6, 7, 8]

def test_difference_update_just_past_threshold():
    """Test boundary: when 4 * len(values) > len(_set), uses rebuild."""
    ss = SortedSet([1, 2, 3, 4, 5, 6, 7])
    result = ss.difference_update([1, 2])
    assert result is ss
    assert list(ss) == [3, 4, 5, 6, 7]

def test_difference_update_single_value_rebuild():
    """Test single value removal triggers rebuild when set is small."""
    ss = SortedSet([1, 2, 3])
    result = ss.difference_update([1])
    assert result is ss
    assert list(ss) == [2, 3]

def test_difference_update_multiple_times():
    """Test difference_update can be called multiple times."""
    ss = SortedSet([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    ss.difference_update([1, 2])
    ss.difference_update([3, 4])
    ss.difference_update([5, 6])
    assert list(ss) == [7, 8, 9, 10]

def test_difference_update_with_strings():
    """Test difference_update works with string values."""
    ss = SortedSet(['a', 'b', 'c', 'd', 'e'])
    result = ss.difference_update(['c', 'd', 'f', 'g'])
    assert result is ss
    assert list(ss) == ['a', 'b', 'e']

def test_difference_update_with_duplicates():
    """Test difference_update handles duplicates in iterables correctly."""
    ss = SortedSet([1, 2, 3, 4, 5])
    result = ss.difference_update([1, 1, 2, 2, 6, 6])
    assert result is ss
    assert list(ss) == [3, 4, 5]

def test_difference_update_single_element_set():
    """Test difference_update on single element set."""
    ss = SortedSet([1])
    result = ss.difference_update([1])
    assert result is ss
    assert len(ss) == 0
    ss = SortedSet([1])
    result = ss.difference_update([2])
    assert result is ss
    assert list(ss) == [1]
