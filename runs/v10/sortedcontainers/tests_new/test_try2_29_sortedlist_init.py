from sortedcontainers import SortedList


def test_init_with_none_explicit():
    """Test initialization with None explicitly - should create empty list."""
    sl = SortedList(None)
    assert list(sl) == []
    assert len(sl) == 0


def test_init_with_range():
    """Test initialization with a range object."""
    sl = SortedList(range(5, 0, -1))
    assert list(sl) == [1, 2, 3, 4, 5]
    assert len(sl) == 5


def test_init_with_set():
    """Test initialization with a set - should preserve all elements in sorted order."""
    sl = SortedList({3, 1, 2, 5, 4})
    assert list(sl) == [1, 2, 3, 4, 5]
    assert len(sl) == 5


def test_init_with_string():
    """Test initialization with a string - each character is an element."""
    sl = SortedList("dcba")
    assert list(sl) == ['a', 'b', 'c', 'd']
    assert len(sl) == 4


def test_init_with_negative_numbers():
    """Test initialization with negative numbers."""
    sl = SortedList([-3, -1, -2, -5, -4])
    assert list(sl) == [-5, -4, -3, -2, -1]
    assert len(sl) == 5


def test_init_with_mixed_positive_negative():
    """Test initialization with mixed positive and negative numbers."""
    sl = SortedList([5, -3, 0, -1, 2])
    assert list(sl) == [-3, -1, 0, 2, 5]
    assert len(sl) == 5


def test_init_with_zeros():
    """Test initialization with zero values."""
    sl = SortedList([0, 0, 0, 0])
    assert list(sl) == [0, 0, 0, 0]
    assert len(sl) == 4


def test_init_then_add():
    """Test that initialization followed by add works correctly."""
    sl = SortedList([1, 3, 5])
    sl.add(2)
    sl.add(4)
    assert list(sl) == [1, 2, 3, 4, 5]
    assert len(sl) == 5


def test_init_then_update():
    """Test that initialization followed by update works correctly."""
    sl = SortedList([10, 20])
    sl.update([5, 15, 25])
    assert list(sl) == [5, 10, 15, 20, 25]
    assert len(sl) == 5


def test_init_then_pop():
    """Test that initialization followed by pop works correctly."""
    sl = SortedList([1, 2, 3, 4, 5])
    assert sl.pop() == 5
    assert list(sl) == [1, 2, 3, 4]
    assert len(sl) == 4


def test_init_with_large_sequence():
    """Test initialization with a larger sequence."""
    sl = SortedList(range(100))
    assert len(sl) == 100
    assert list(sl)[:5] == [0, 1, 2, 3, 4]
    assert list(sl)[-5:] == [95, 96, 97, 98, 99]


def test_init_with_empty_set():
    """Test initialization with an empty set."""
    sl = SortedList(set())
    assert list(sl) == []
    assert len(sl) == 0