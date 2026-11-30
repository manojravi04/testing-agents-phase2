from sortedcontainers import SortedKeyList


def test_update_empty_list():
    """Test update with empty list - condition should be True (bulk path)."""
    # len(values) = 0, self._len = 0, so 0 * 4 >= 0 is True
    skl = SortedKeyList([1, 2, 3])
    skl.update([])
    assert list(skl) == [1, 2, 3]
    assert len(skl) == 3


def test_update_small_list():
    """Test update with small list where condition is True (bulk path)."""
    # len(values) = 3, self._len = 5, so 3 * 4 = 12 >= 5 is True
    skl = SortedKeyList(range(5))
    skl.update([4, 3, 2])
    assert list(skl) == [0, 1, 2, 3, 4]
    assert len(skl) == 5


def test_update_just_below_threshold():
    """Test update where len(values) * 4 < self._len (individual add path)."""
    # len(values) = 1, self._len = 5, so 1 * 4 = 4 >= 5 is False
    skl = SortedKeyList(range(5))
    skl.update([10])
    assert list(skl) == [0, 1, 2, 3, 4, 10]
    assert len(skl) == 6


def test_update_at_threshold():
    """Test update where len(values) * 4 == self._len (boundary)."""
    # len(values) = 2, self._len = 8, so 2 * 4 = 8 >= 8 is True
    skl = SortedKeyList(range(8))
    skl.update([9, 10])
    assert list(skl) == [0, 1, 2, 3, 4, 5, 6, 7, 9, 10]
    assert len(skl) == 10


def test_update_just_above_threshold():
    """Test update where len(values) * 4 > self._len (bulk path)."""
    # len(values) = 3, self._len = 10, so 3 * 4 = 12 >= 10 is True
    skl = SortedKeyList(range(10))
    skl.update([11, 12, 13])
    assert list(skl) == [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13]
    assert len(skl) == 13


def test_update_with_key_function():
    """Test update with key function - results should be sorted by key."""
    # len(values) = 3, self._len = 0, so 3 * 4 = 12 >= 0 is True
    from operator import neg
    skl = SortedKeyList(key=neg)
    skl.update([3, 1, 2])
    # With neg key: 3 -> -3, 1 -> -1, 2 -> -2
    # Sorted by neg: -1, -2, -3 which means values: 1, 2, 3
    assert list(skl) == [1, 2, 3]
    assert len(skl) == 3


def test_update_multiple_times():
    """Test multiple updates to verify state consistency."""
    # First update: len(values) = 1, self._len = 0, so 1 * 4 = 4 >= 0 is True
    skl = SortedKeyList()
    skl.update([5])
    assert list(skl) == [5]
    
    # Second update: len(values) = 2, self._len = 1, so 2 * 4 = 8 >= 1 is True
    skl.update([1, 2])
    assert list(skl) == [1, 2, 5]
    assert len(skl) == 3


def test_update_with_duplicates():
    """Test update with duplicate values."""
    # len(values) = 4, self._len = 0, so 4 * 4 = 16 >= 0 is True
    skl = SortedKeyList()
    skl.update([1, 1, 2, 2])
    assert list(skl) == [1, 1, 2, 2]
    assert len(skl) == 4