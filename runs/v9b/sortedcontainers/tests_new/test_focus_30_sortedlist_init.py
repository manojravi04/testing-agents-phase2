from sortedcontainers import SortedList


def test_init_empty():
    """Test initialization with no arguments creates empty list."""
    sl = SortedList()
    assert list(sl) == []
    assert len(sl) == 0


def test_init_with_unsorted_iterable():
    """Test initialization sorts unsorted values correctly."""
    sl = SortedList([3, 1, 2, 5, 4])
    assert list(sl) == [1, 2, 3, 4, 5]


def test_init_single_element():
    """Test initialization with single element."""
    sl = SortedList([42])
    assert list(sl) == [42]


def test_init_with_duplicates():
    """Test initialization preserves duplicates in sorted order."""
    sl = SortedList([3, 1, 3, 2, 1])
    assert list(sl) == [1, 1, 2, 3, 3]


def test_init_empty_list():
    """Test initialization with empty list."""
    sl = SortedList([])
    assert list(sl) == []


def test_init_with_generator():
    """Test initialization with generator."""
    def gen():
        yield 3
        yield 1
        yield 2
    sl = SortedList(gen())
    assert list(sl) == [1, 2, 3]


def test_init_with_negative_numbers():
    """Test initialization with negative numbers."""
    sl = SortedList([-5, 3, -1, 0, 2])
    assert list(sl) == [-5, -1, 0, 2, 3]


def test_init_with_mixed_positive_negative():
    """Test initialization with mixed positive and negative numbers."""
    sl = SortedList([10, -10, 0, 5, -5])
    assert list(sl) == [-10, -5, 0, 5, 10]