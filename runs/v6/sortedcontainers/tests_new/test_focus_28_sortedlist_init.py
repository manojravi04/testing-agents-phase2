from sortedcontainers import SortedList


def test_init_empty():
    """Test initialization with no arguments creates empty sorted list."""
    sl = SortedList()
    assert sl == []
    assert len(sl) == 0


def test_init_with_unsorted_list():
    """Test initialization with unsorted list produces sorted result."""
    sl = SortedList([3, 1, 2, 5, 4])
    # Values should be sorted: 1, 2, 3, 4, 5
    assert sl == [1, 2, 3, 4, 5]
    assert len(sl) == 5


def test_init_with_empty_list():
    """Test initialization with empty list."""
    sl = SortedList([])
    assert sl == []
    assert len(sl) == 0


def test_init_with_tuple():
    """Test initialization with tuple of values."""
    sl = SortedList((3, 1, 2, 5, 4))
    # Values should be sorted: 1, 2, 3, 4, 5
    assert sl == [1, 2, 3, 4, 5]
    assert len(sl) == 5


def test_init_with_generator():
    """Test initialization with generator."""
    def gen():
        yield 3
        yield 1
        yield 2
        yield 5
        yield 4
    
    sl = SortedList(gen())
    # Values should be sorted: 1, 2, 3, 4, 5
    assert sl == [1, 2, 3, 4, 5]
    assert len(sl) == 5


def test_init_with_strings():
    """Test initialization with string values."""
    sl = SortedList(['e', 'a', 'c', 'd', 'b'])
    # Values should be sorted alphabetically: a, b, c, d, e
    assert sl == ['a', 'b', 'c', 'd', 'e']
    assert len(sl) == 5


def test_init_with_duplicates():
    """Test initialization with duplicate values."""
    sl = SortedList([3, 1, 1, 2, 5, 4, 4])
    # Values should be sorted with duplicates preserved: 1, 1, 2, 3, 4, 4, 5
    assert sl == [1, 1, 2, 3, 4, 4, 5]
    assert len(sl) == 7


def test_init_with_negative_numbers():
    """Test initialization with negative numbers."""
    sl = SortedList([-5, 3, -1, 2, 5, -3])
    # Values should be sorted: -5, -3, -1, 2, 3, 5
    assert sl == [-5, -3, -1, 2, 3, 5]
    assert len(sl) == 6


def test_init_with_single_element():
    """Test initialization with single element."""
    sl = SortedList([42])
    assert sl == [42]
    assert len(sl) == 1


def test_init_with_zero():
    """Test initialization with zero value."""
    sl = SortedList([0])
    assert sl == [0]
    assert len(sl) == 1


def test_init_with_floats():
    """Test initialization with float values."""
    sl = SortedList([3.5, 1.2, 2.8, 5.0, 4.1])
    # Values should be sorted: 1.2, 2.8, 3.5, 4.1, 5.0
    assert sl == [1.2, 2.8, 3.5, 4.1, 5.0]
    assert len(sl) == 5


def test_init_with_large_sequence():
    """Test initialization with larger sequence."""
    sl = SortedList(range(100))
    # Values should be sorted 0 through 99
    assert sl == list(range(100))
    assert len(sl) == 100
    assert sl[0] == 0
    assert sl[-1] == 99


def test_init_then_access():
    """Test that values can be accessed after initialization."""
    sl = SortedList([5, 2, 8, 1])
    # Values should be sorted: 1, 2, 5, 8
    assert sl == [1, 2, 5, 8]
    assert sl[0] == 1
    assert sl[-1] == 8
    assert sl[2] == 5