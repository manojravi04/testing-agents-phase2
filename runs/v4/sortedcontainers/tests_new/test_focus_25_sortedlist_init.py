from sortedcontainers import SortedList


def test_init_empty():
    """Test initialization with no arguments creates empty list."""
    sl = SortedList()
    assert len(sl) == 0
    assert sl == []


def test_init_unsorted():
    """Test initialization with unsorted list creates sorted result."""
    sl = SortedList([3, 1, 2, 5, 4])
    assert len(sl) == 5
    assert sl == [1, 2, 3, 4, 5]


def test_init_sorted():
    """Test initialization with already sorted list."""
    sl = SortedList([1, 2, 3, 4, 5])
    assert len(sl) == 5
    assert sl == [1, 2, 3, 4, 5]


def test_init_duplicates():
    """Test initialization with duplicate values preserves all duplicates."""
    sl = SortedList([1, 2, 2, 3, 3, 3])
    assert len(sl) == 6
    assert sl == [1, 2, 2, 3, 3, 3]


def test_init_single():
    """Test initialization with single element."""
    sl = SortedList([42])
    assert len(sl) == 1
    assert sl == [42]


def test_init_empty_list():
    """Test initialization with empty list."""
    sl = SortedList([])
    assert len(sl) == 0
    assert sl == []


def test_init_none():
    """Test initialization with None (should be same as empty)."""
    sl = SortedList(None)
    assert len(sl) == 0
    assert sl == []


def test_init_generator():
    """Test initialization with generator expression."""
    sl = SortedList(x for x in range(5, 0, -1))
    assert len(sl) == 5
    assert sl == [1, 2, 3, 4, 5]