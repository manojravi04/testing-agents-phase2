from sortedcontainers import SortedList


def test_discard_value_exists():
    """Test that discard removes a value that exists in the list."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(3)
    assert list(sl) == [1, 2, 4, 5]


def test_discard_value_not_exists():
    """Test that discard does nothing when value is not a member."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(10)
    assert list(sl) == [1, 2, 3, 4, 5]


def test_discard_empty_list():
    """Test discard on an empty list."""
    sl = SortedList([])
    sl.discard(1)
    assert list(sl) == []


def test_discard_first_element():
    """Test discard removes the first element."""
    sl = SortedList([1, 2, 3])
    sl.discard(1)
    assert list(sl) == [2, 3]


def test_discard_last_element():
    """Test discard removes the last element."""
    sl = SortedList([1, 2, 3])
    sl.discard(3)
    assert list(sl) == [1, 2]


def test_discard_duplicate_values():
    """Test discard removes only one occurrence of duplicate values."""
    sl = SortedList([1, 2, 2, 3, 3, 3])
    sl.discard(2)
    assert list(sl) == [1, 2, 3, 3, 3]


def test_discard_multiple_times():
    """Test discard can be called multiple times safely."""
    sl = SortedList([1, 2, 3])
    sl.discard(2)
    sl.discard(2)  # Should do nothing on second call
    assert list(sl) == [1, 3]


def test_discard_non_numeric_values():
    """Test discard works with non-numeric comparable values."""
    sl = SortedList(['a', 'b', 'c', 'd'])
    sl.discard('b')
    assert list(sl) == ['a', 'c', 'd']


def test_discard_empty_string():
    """Test discard works with empty string value."""
    sl = SortedList(['a', '', 'c'])
    sl.discard('')
    assert list(sl) == ['a', 'c']


def test_discard_negative_values():
    """Test discard works with negative values."""
    sl = SortedList([-5, -2, 0, 3, 7])
    sl.discard(-2)
    assert list(sl) == [-5, 0, 3, 7]


def test_discard_float_values():
    """Test discard works with float values."""
    sl = SortedList([1.5, 2.5, 3.5])
    sl.discard(2.5)
    assert list(sl) == [1.5, 3.5]


def test_discard_mixed_positive_negative():
    """Test discard with values spanning from negative to positive."""
    sl = SortedList([-10, -5, 0, 5, 10])
    sl.discard(0)
    assert list(sl) == [-10, -5, 5, 10]


def test_discard_single_element_list():
    """Test discard on a single element list."""
    sl = SortedList([42])
    sl.discard(42)
    assert list(sl) == []


def test_discard_preserves_order():
    """Test that discard maintains sorted order."""
    sl = SortedList([1, 3, 5, 7, 9])
    sl.discard(5)
    assert list(sl) == [1, 3, 7, 9]
    assert sl == [1, 3, 7, 9]