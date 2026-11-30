from sortedcontainers import SortedList

def test_update_empty_list():
    """Test update on an empty SortedList."""
    sl = SortedList()
    sl.update([3, 1, 2])
    assert list(sl) == [1, 2, 3]

def test_update_multiple_times():
    """Test multiple update calls to check state after several operations."""
    sl = SortedList([100, 200])
    sl.update([50])
    assert list(sl) == [50, 100, 200]
    sl.update([150, 250])
    assert list(sl) == [50, 100, 150, 200, 250]

def test_update_with_duplicates():
    """Test update with duplicate values."""
    sl = SortedList([1, 2, 3])
    sl.update([2, 2, 3])
    assert list(sl) == [1, 2, 2, 2, 3, 3]

def test_update_with_unsorted_input():
    """Test update with reverse sorted input."""
    sl = SortedList([10, 20, 30])
    sl.update([30, 20, 10])
    assert list(sl) == [10, 10, 20, 20, 30, 30]

def test_update_empty_iterable():
    """Test update with empty iterable."""
    sl = SortedList([1, 2, 3])
    sl.update([])
    assert list(sl) == [1, 2, 3]

def test_update_single_item():
    """Test update with single item."""
    sl = SortedList([10, 20])
    sl.update([15])
    assert list(sl) == [10, 15, 20]

def test_update_many_items():
    """Test update with many items to ensure correctness."""
    sl = SortedList(range(50))
    sl.update(range(50, 100))
    assert list(sl) == list(range(100))

def test_update_with_negative_numbers():
    """Test update with negative numbers."""
    sl = SortedList([10, 20, 30])
    sl.update([-10, -5, 0])
    assert list(sl) == [-10, -5, 0, 10, 20, 30]

def test_update_with_floats():
    """Test update with float values."""
    sl = SortedList([1.0, 3.0, 5.0])
    sl.update([2.5, 4.0])
    assert list(sl) == [1.0, 2.5, 3.0, 4.0, 5.0]

def test_update_with_strings():
    """Test update with string values."""
    sl = SortedList(['e', 'a', 'c'])
    sl.update(['b', 'd'])
    assert list(sl) == ['a', 'b', 'c', 'd', 'e']
