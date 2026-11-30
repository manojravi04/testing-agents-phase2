from sortedcontainers import SortedList


def test_init_empty():
    """Test creating an empty SortedList with no arguments."""
    sl = SortedList()
    assert list(sl) == []
    assert len(sl) == 0


def test_init_empty_list():
    """Test creating a SortedList with an empty list."""
    sl = SortedList([])
    assert list(sl) == []
    assert len(sl) == 0


def test_init_unsorted():
    """Test that unsorted input is sorted in the SortedList."""
    sl = SortedList([3, 1, 2, 5, 4])
    assert list(sl) == [1, 2, 3, 4, 5]


def test_init_single_element():
    """Test creating a SortedList with a single element."""
    sl = SortedList([42])
    assert list(sl) == [42]
    assert len(sl) == 1


def test_init_none_iterable():
    """Test that None as iterable behaves like no iterable."""
    sl = SortedList(None)
    assert list(sl) == []
    assert len(sl) == 0


def test_init_strings():
    """Test initializing with strings, which should be sorted alphabetically."""
    sl = SortedList(['e', 'a', 'c', 'd', 'b'])
    assert list(sl) == ['a', 'b', 'c', 'd', 'e']


def test_init_duplicates():
    """Test that duplicate values are preserved in SortedList."""
    sl = SortedList([1, 2, 2, 3, 3, 3, 4])
    assert list(sl) == [1, 2, 2, 3, 3, 3, 4]
    assert sl.count(2) == 2
    assert sl.count(3) == 3


def test_init_large_unsorted():
    """Test initialization with a large unsorted iterable."""
    data = list(range(100, 0, -1))  # 100, 99, ..., 1
    sl = SortedList(data)
    expected = list(range(1, 101))  # 1, 2, ..., 100
    assert list(sl) == expected
    assert len(sl) == 100