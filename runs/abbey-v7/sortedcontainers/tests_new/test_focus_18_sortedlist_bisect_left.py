from sortedcontainers import SortedList


def test_empty_list_returns_zero():
    """Test bisect_left on empty SortedList returns 0 (insertion point at start)."""
    sl = SortedList()
    assert sl.bisect_left(0) == 0
    assert sl.bisect_left(100) == 0
    assert sl.bisect_left(-50) == 0


def test_empty_list_with_negative_value():
    """Test bisect_left on empty SortedList returns 0 for negative value."""
    sl = SortedList()
    assert sl.bisect_left(-1) == 0


def test_single_element_insertion_before():
    """Test bisect_left returns 0 when value is less than single element."""
    sl = SortedList([10])
    assert sl.bisect_left(5) == 0
    assert sl.bisect_left(9) == 0


def test_single_element_insertion_at():
    """Test bisect_left returns 0 when value equals single element (left of existing)."""
    sl = SortedList([10])
    assert sl.bisect_left(10) == 0


def test_single_element_insertion_after():
    """Test bisect_left returns 1 when value is greater than single element."""
    sl = SortedList([10])
    assert sl.bisect_left(11) == 1
    assert sl.bisect_left(100) == 1


def test_two_elements_boundary_values():
    """Test bisect_left with two elements at various positions."""
    sl = SortedList([1, 5])
    assert sl.bisect_left(0) == 0  # before first
    assert sl.bisect_left(1) == 0  # at first (left of existing)
    assert sl.bisect_left(2) == 1  # between
    assert sl.bisect_left(5) == 1  # at second (left of existing)
    assert sl.bisect_left(6) == 2  # after second


def test_three_elements_with_duplicates():
    """Test bisect_left with duplicates returns index before all existing values."""
    sl = SortedList([1, 2, 2, 3])
    assert sl.bisect_left(1) == 0
    assert sl.bisect_left(2) == 1  # before first 2
    assert sl.bisect_left(3) == 3
    assert sl.bisect_left(0) == 0
    assert sl.bisect_left(4) == 4


def test_insertion_point_matches_bisect_module():
    """Test bisect_left behavior matches standard library bisect module."""
    import bisect
    sl = SortedList([1, 3, 5, 7, 9])
    test_values = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    for v in test_values:
        sl_idx = sl.bisect_left(v)
        std_idx = bisect.bisect_left([1, 3, 5, 7, 9], v)
        assert sl_idx == std_idx, f"Value {v}: sortedcontainers={sl_idx}, std={std_idx}"