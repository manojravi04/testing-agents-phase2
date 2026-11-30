from sortedcontainers import SortedList


def test_update_empty_list():
    """Test update with empty iterable when list is empty."""
    sl = SortedList()
    sl.update([])
    assert sl == SortedList()
    assert len(sl) == 0


def test_update_small_list_to_empty():
    """Test update with small values when list is empty."""
    sl = SortedList()
    sl.update([3, 1, 2])
    assert sl == SortedList([1, 2, 3])


def test_update_existing_list_small_addition():
    """Test update with small addition to existing list - should add one by one."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.update([10, 20])
    # Docstring says update adds all values from iterable
    # When len(values) * 4 < self._len, items are added one by one
    # 2 * 4 = 8, self._len = 5, so 8 >= 5 is True, but we test the else case
    # Actually 8 >= 5, so it should rebuild. Let's test with larger base list.
    sl2 = SortedList(list(range(100)))
    sl2.update([1000, 2000])
    # 2 * 4 = 8, self._len = 100, so 8 >= 100 is False
    # Items should be added one by one
    assert len(sl2) == 102
    assert 1000 in sl2
    assert 2000 in sl2


def test_update_existing_list_large_addition():
    """Test update with large addition that triggers rebuild."""
    sl = SortedList(list(range(10)))
    sl.update(list(range(10, 20)))
    # len(values) = 10, self._len = 10
    # 10 * 4 = 40 >= 10 is True, so rebuild should happen
    # After update, list should contain all values 0-19 sorted
    assert sl == SortedList(list(range(20)))
    assert len(sl) == 20


def test_update_boundary_condition():
    """Test at the boundary where len(values) * 4 >= self._len."""
    # When len(values) * 4 == self._len exactly, rebuild should happen
    sl = SortedList(list(range(20)))  # _len = 20
    sl.update(list(range(20, 30)))  # len(values) = 10, 10*4 = 40 >= 20
    # Rebuild happens, all values should be present and sorted
    assert sl == SortedList(list(range(30)))
    assert len(sl) == 30


def test_update_boundary_condition_just_below():
    """Test just below the threshold where rebuild should NOT happen."""
    # We need len(values) * 4 < self._len for no rebuild
    # If _len = 17, then len(values) * 4 < 17 means len(values) <= 4
    sl = SortedList(list(range(17)))
    sl.update([100, 200, 300])  # len(values) = 3, 3*4 = 12 < 17
    # No rebuild, items added one by one
    assert len(sl) == 20
    assert 100 in sl
    assert 200 in sl
    assert 300 in sl


def test_update_boundary_condition_just_above():
    """Test just above the threshold where rebuild SHOULD happen."""
    # If _len = 13, then len(values) * 4 >= 13 means len(values) >= 4
    sl = SortedList(list(range(13)))
    sl.update([100, 200, 300, 400])  # len(values) = 4, 4*4 = 16 >= 13
    # Rebuild happens
    assert len(sl) == 17
    assert 100 in sl
    assert 200 in sl
    assert 300 in sl
    assert 400 in sl


def test_update_with_duplicates():
    """Test update preserves duplicates in sorted order."""
    sl = SortedList()
    sl.update([3, 1, 2, 1, 3])
    # After sorting: [1, 1, 2, 3, 3]
    assert sl == SortedList([1, 1, 2, 3, 3])
    assert len(sl) == 5
    assert sl.count(1) == 2
    assert sl.count(3) == 2


def test_update_preserves_order_after_rebuild():
    """Test that rebuild maintains correct sorted order."""
    sl = SortedList(list(range(100)))
    sl.update(list(range(100, 200)))
    # Rebuild happens (100*4 = 400 >= 100)
    # All values 0-199 should be present in sorted order
    assert sl == SortedList(list(range(200)))
    assert sl[0] == 0
    assert sl[99] == 99
    assert sl[100] == 100
    assert sl[199] == 199
    assert len(sl) == 200


def test_update_with_negative_numbers():
    """Test update with negative numbers."""
    sl = SortedList()
    sl.update([-3, -1, -2])
    # After sorting: [-3, -2, -1]
    assert sl == SortedList([-3, -2, -1])


def test_update_mixed_positive_negative():
    """Test update with mixed positive and negative numbers."""
    sl = SortedList(list(range(5)))  # [0, 1, 2, 3, 4]
    sl.update([-1, -2, -3])  # len(values) = 3, 3*4 = 12 >= 5
    # Rebuild happens
    # All values: -3, -2, -1, 0, 1, 2, 3, 4
    expected = SortedList([-3, -2, -1, 0, 1, 2, 3, 4])
    assert sl == expected
    assert len(sl) == 8