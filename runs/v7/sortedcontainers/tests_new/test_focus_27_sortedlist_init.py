from sortedcontainers import SortedList


def test_init_empty():
    """Test initialization with no arguments creates empty sorted list."""
    sl = SortedList()
    assert list(sl) == []


def test_init_empty_with_none():
    """Test initialization with explicit None creates empty sorted list."""
    sl = SortedList(None)
    assert list(sl) == []


def test_init_list():
    """Test initialization with a list of unsorted values."""
    sl = SortedList([3, 1, 2, 5, 4])
    assert list(sl) == [1, 2, 3, 4, 5]


def test_init_tuple():
    """Test initialization with a tuple."""
    sl = SortedList((5, 2, 8, 1, 9))
    assert list(sl) == [1, 2, 5, 8, 9]


def test_init_generator():
    """Test initialization with a generator."""
    def gen():
        yield 7
        yield 3
        yield 1
        yield 9
        yield 5
    sl = SortedList(gen())
    assert list(sl) == [1, 3, 5, 7, 9]


def test_init_duplicates():
    """Test initialization with duplicate values."""
    sl = SortedList([3, 3, 1, 1, 2])
    assert list(sl) == [1, 1, 2, 3, 3]


def test_init_single_element():
    """Test initialization with a single element."""
    sl = SortedList([42])
    assert list(sl) == [42]


def test_init_empty_iterable():
    """Test initialization with an empty list."""
    sl = SortedList([])
    assert list(sl) == []


def test_init_already_sorted():
    """Test initialization with already sorted values."""
    sl = SortedList([1, 2, 3, 4, 5])
    assert list(sl) == [1, 2, 3, 4, 5]


def test_init_reverse_sorted():
    """Test initialization with reverse sorted values."""
    sl = SortedList([5, 4, 3, 2, 1])
    assert list(sl) == [1, 2, 3, 4, 5]


def test_init_mixed_types():
    """Test initialization with mixed comparable types (strings)."""
    sl = SortedList(['e', 'a', 'c', 'd', 'b'])
    assert list(sl) == ['a', 'b', 'c', 'd', 'e']