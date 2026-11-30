from sortedcontainers import SortedList

def test_init_empty():
    """Test initialization with no arguments - creates empty sorted list."""
    sl = SortedList()
    assert list(sl) == []
    assert len(sl) == 0

def test_init_with_list():
    """Test initialization with an unsorted list - should be sorted."""
    sl = SortedList([3, 1, 2, 5, 4])
    assert list(sl) == [1, 2, 3, 4, 5]
    assert len(sl) == 5

def test_init_with_empty_list():
    """Test initialization with an empty list."""
    sl = SortedList([])
    assert list(sl) == []
    assert len(sl) == 0

def test_init_with_tuple():
    """Test initialization with a tuple."""
    sl = SortedList((5, 3, 1, 4, 2))
    assert list(sl) == [1, 2, 3, 4, 5]
    assert len(sl) == 5

def test_init_with_generator():
    """Test initialization with a generator expression."""
    sl = SortedList((x for x in [3, 1, 2, 5, 4]))
    assert list(sl) == [1, 2, 3, 4, 5]
    assert len(sl) == 5

def test_init_with_duplicates():
    """Test initialization with duplicate values."""
    sl = SortedList([3, 1, 1, 5, 4, 1])
    assert list(sl) == [1, 1, 1, 3, 4, 5]
    assert len(sl) == 6

def test_init_internal_state():
    """Test that internal state is initialized correctly."""
    sl = SortedList([3, 1, 2])
    assert sl._len == 3
    assert sl._offset == 0
    assert len(sl._lists) > 0
    sl._check()

def test_init_single_element():
    """Test initialization with exactly one element."""
    sl = SortedList([42])
    assert list(sl) == [42]
    assert len(sl) == 1
    assert sl._offset == 0
    sl._check()

def test_init_already_sorted():
    """Test initialization with already sorted list."""
    sl = SortedList([1, 2, 3, 4, 5])
    assert list(sl) == [1, 2, 3, 4, 5]
    assert len(sl) == 5
    assert sl._offset == 0
    sl._check()

def test_init_reverse_sorted():
    """Test initialization with reverse sorted list."""
    sl = SortedList([5, 4, 3, 2, 1])
    assert list(sl) == [1, 2, 3, 4, 5]
    assert len(sl) == 5
    assert sl._offset == 0
    sl._check()
