from sortedcontainers import SortedSet


def test_update_small_existing_set_triggers_rebuild():
    """Test update on small set where rebuild is triggered."""
    ss = SortedSet([1, 2, 3])
    result = ss.update([4, 5, 6])
    assert result is ss
    assert list(ss) == [1, 2, 3, 4, 5, 6]


def test_update_small_existing_set_no_rebuild():
    """Test update on small set where rebuild is NOT triggered."""
    ss = SortedSet([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    result = ss.update([11])
    assert result is ss
    assert list(ss) == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]


def test_update_empty_set():
    """Test update on empty set."""
    ss = SortedSet()
    result = ss.update([1, 2, 3])
    assert result is ss
    assert list(ss) == [1, 2, 3]


def test_update_with_duplicates():
    """Test update preserves sorted order with duplicates."""
    ss = SortedSet([1, 3, 5])
    result = ss.update([2, 4, 1, 3, 5, 6])
    assert result is ss
    assert list(ss) == [1, 2, 3, 4, 5, 6]


def test_update_multiple_iterables():
    """Test update with multiple iterable arguments."""
    ss = SortedSet([1, 2])
    result = ss.update([3, 4], [5, 6])
    assert result is ss
    assert list(ss) == [1, 2, 3, 4, 5, 6]


def test_update_with_empty_iterables():
    """Test update with some empty iterables."""
    ss = SortedSet([1, 2, 3])
    result = ss.update([], [4, 5], [])
    assert result is ss
    assert list(ss) == [1, 2, 3, 4, 5]


def test_update_boundary_threshold():
    """Test update at the rebuild threshold boundary."""
    # With 10 existing elements, rebuild triggers when 4*len(values) > 10
    # 4*2 = 8, which is NOT > 10, so no rebuild
    ss = SortedSet(range(10))
    result = ss.update([11, 12])
    assert result is ss
    assert list(ss) == list(range(10)) + [11, 12]


def test_update_boundary_threshold_plus_one():
    """Test update just past the rebuild threshold boundary."""
    # With 10 existing elements, rebuild triggers when 4*len(values) > 10
    # 4*3 = 12, which IS > 10, so rebuild happens
    ss = SortedSet(range(10))
    result = ss.update([11, 12, 13])
    assert result is ss
    assert list(ss) == list(range(10)) + [11, 12, 13]


def test_update_single_element_set():
    """Test update on single element set where rebuild is triggered."""
    ss = SortedSet([1])
    result = ss.update([2, 3, 4])
    assert result is ss
    assert list(ss) == [1, 2, 3, 4]


def test_update_single_element_set_no_rebuild():
    """Test update on single element set where rebuild is NOT triggered."""
    ss = SortedSet([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    result = ss.update([11])
    assert result is ss
    assert list(ss) == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]


def test_update_returns_self():
    """Test that update returns self for chaining."""
    ss = SortedSet([1, 2, 3])
    result = ss.update([4, 5])
    assert result is ss
    assert ss.update([6, 7]) is ss
    assert list(ss) == [1, 2, 3, 4, 5, 6, 7]


def test_update_with_string_iterable():
    """Test update with string iterable (each character is a value)."""
    ss = SortedSet(['a', 'c', 'e'])
    result = ss.update('b', 'd')
    assert result is ss
    assert list(ss) == ['a', 'b', 'c', 'd', 'e']