from sortedcontainers import SortedList


def test_update_empty_sortedList():
    """Test update on empty SortedList with no existing values."""
    sl = SortedList()
    sl.update([3, 1, 2])
    assert list(sl) == [1, 2, 3]


def test_update_small_iterable_on_large_list():
    """Test when len(values) * 4 < self._len, should add individually."""
    # len(values)=3, 3*4=12, self._len=100, so 12 < 100, no rebuild
    sl = SortedList(range(100))
    sl.update([5, 10, 15])
    # Expected: 100 + 3 = 103 elements
    assert len(sl) == 103
    # Expected: original range(100) plus 5, 10, 15 in sorted order
    assert list(sl) == list(range(100)) + [5, 10, 15]


def test_update_many_values_small_list():
    """Test when len(values) * 4 >= self._len, should rebuild."""
    # len(values)=50, 50*4=200, self._len=10, so 200 >= 10, rebuild
    sl = SortedList(range(10))
    sl.update(range(50))
    # Expected: 10 + 50 = 60 elements
    assert len(sl) == 60
    # Expected: sorted list of all values
    assert list(sl) == list(range(60))


def test_update_boundary_equal():
    """Test boundary where len(values) * 4 == self._len exactly."""
    # len(values)=2, 2*4=8, self._len=8, so 8 >= 8, rebuild
    sl = SortedList(range(8))
    sl.update([100, 200])
    # Expected: 8 + 2 = 10 elements
    assert len(sl) == 10
    # Expected: sorted list of all values
    assert list(sl) == list(range(8)) + [100, 200]


def test_update_boundary_just_below():
    """Test just below boundary where len(values) * 4 < self._len."""
    # len(values)=1, 1*4=4, self._len=8, so 4 < 8, no rebuild
    sl = SortedList(range(8))
    sl.update([100])
    # Expected: 8 + 1 = 9 elements
    assert len(sl) == 9
    # Expected: original range(8) plus 100
    assert list(sl) == list(range(8)) + [100]


def test_update_boundary_just_above():
    """Test just above boundary where len(values) * 4 > self._len."""
    # len(values)=3, 3*4=12, self._len=8, so 12 >= 8, rebuild
    sl = SortedList(range(8))
    sl.update([100, 200, 300])
    # Expected: 8 + 3 = 11 elements
    assert len(sl) == 11
    # Expected: sorted list of all values
    assert list(sl) == list(range(8)) + [100, 200, 300]


def test_update_empty_iterable():
    """Test update with empty iterable."""
    sl = SortedList([1, 2, 3])
    sl.update([])
    # Expected: no change
    assert len(sl) == 3
    assert list(sl) == [1, 2, 3]


def test_update_duplicate_values():
    """Test update with duplicate values."""
    sl = SortedList()
    sl.update([1, 1, 1, 2, 2])
    # Expected: all values added, including duplicates
    assert len(sl) == 5
    assert list(sl) == [1, 1, 1, 2, 2]