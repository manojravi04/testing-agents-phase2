from sortedcontainers import SortedList


def test_init_empty():
    """Test initialization with no arguments creates empty list."""
    sl = SortedList()
    assert len(sl) == 0
    assert list(sl) == []


def test_init_unsorted_iterable():
    """Test initialization with unsorted iterable creates sorted list."""
    sl = SortedList([3, 1, 2, 5, 4])
    assert list(sl) == [1, 2, 3, 4, 5]


def test_init_already_sorted():
    """Test initialization with already sorted iterable."""
    sl = SortedList([1, 2, 3, 4, 5])
    assert list(sl) == [1, 2, 3, 4, 5]


def test_init_reversed():
    """Test initialization with reversed iterable creates sorted list."""
    sl = SortedList([5, 4, 3, 2, 1])
    assert list(sl) == [1, 2, 3, 4, 5]


def test_init_with_duplicates():
    """Test initialization with duplicate values."""
    sl = SortedList([1, 2, 1, 3, 2])
    assert list(sl) == [1, 1, 2, 2, 3]


def test_init_with_strings():
    """Test initialization with string values."""
    sl = SortedList(['e', 'a', 'c', 'd', 'b'])
    assert list(sl) == ['a', 'b', 'c', 'd', 'e']


def test_init_with_range():
    """Test initialization with range object."""
    sl = SortedList(range(5))
    assert list(sl) == [0, 1, 2, 3, 4]


def test_init_single_element():
    """Test initialization with single element."""
    sl = SortedList([42])
    assert len(sl) == 1
    assert sl[0] == 42
    assert sl[-1] == 42