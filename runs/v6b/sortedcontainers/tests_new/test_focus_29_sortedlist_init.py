from sortedcontainers import SortedList


def test_init_empty():
    """Test initialization with no arguments creates empty list."""
    sl = SortedList()
    assert len(sl) == 0
    assert list(sl) == []


def test_init_with_list():
    """Test initialization with a list of unsorted values."""
    sl = SortedList([3, 1, 2, 5, 4])
    assert list(sl) == [1, 2, 3, 4, 5]


def test_init_with_single_element():
    """Test initialization with a single element."""
    sl = SortedList([42])
    assert len(sl) == 1
    assert list(sl) == [42]
    assert sl[0] == 42


def test_init_with_duplicates():
    """Test initialization with duplicate values."""
    sl = SortedList([1, 1, 1, 2, 2, 3])
    assert len(sl) == 6
    assert list(sl) == [1, 1, 1, 2, 2, 3]
    assert sl.count(1) == 3
    assert sl.count(2) == 2


def test_init_with_strings():
    """Test initialization with string values."""
    sl = SortedList(['e', 'a', 'c', 'd', 'b'])
    assert list(sl) == ['a', 'b', 'c', 'd', 'e']


def test_init_with_empty_list():
    """Test initialization with an empty list."""
    sl = SortedList([])
    assert len(sl) == 0
    assert list(sl) == []


def test_init_with_generator():
    """Test initialization with a generator."""
    def gen():
        yield 3
        yield 1
        yield 2
        yield 5
        yield 4
    
    sl = SortedList(gen())
    assert list(sl) == [1, 2, 3, 4, 5]


def test_init_with_negative_numbers():
    """Test initialization with negative numbers."""
    sl = SortedList([-1, -5, 0, 3, -2])
    assert list(sl) == [-5, -2, -1, 0, 3]


def test_init_then_add():
    """Test that initialization and subsequent add work correctly."""
    sl = SortedList([1, 3])
    sl.add(2)
    assert list(sl) == [1, 2, 3]
    
    sl = SortedList([])
    sl.add(1)
    sl.add(2)
    sl.add(3)
    assert list(sl) == [1, 2, 3]


def test_init_then_indexing():
    """Test that indexing works correctly after initialization."""
    sl = SortedList([5, 2, 8, 1, 9])
    assert sl[0] == 1
    assert sl[1] == 2
    assert sl[2] == 5
    assert sl[3] == 8
    assert sl[4] == 9
    assert sl[-1] == 9
    assert sl[-2] == 8