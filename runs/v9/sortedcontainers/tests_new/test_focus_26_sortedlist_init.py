from sortedcontainers import SortedList
import pytest

def test_init_empty():
    """Test initialization with no arguments creates empty list."""
    sl = SortedList()
    assert list(sl) == []
    assert len(sl) == 0

def test_init_with_list():
    """Test initialization with unsorted list creates sorted list."""
    sl = SortedList([3, 1, 2, 5, 4])
    assert list(sl) == [1, 2, 3, 4, 5]
    assert len(sl) == 5

def test_init_with_single_element():
    """Test initialization with single element."""
    sl = SortedList([42])
    assert list(sl) == [42]
    assert len(sl) == 1

def test_init_with_duplicate_elements():
    """Test initialization with duplicate elements."""
    sl = SortedList([1, 2, 1, 3, 2])
    assert list(sl) == [1, 1, 2, 2, 3]
    assert len(sl) == 5

def test_init_with_empty_list():
    """Test initialization with empty list."""
    sl = SortedList([])
    assert list(sl) == []
    assert len(sl) == 0

def test_init_with_strings():
    """Test initialization with string values."""
    sl = SortedList(['e', 'a', 'c', 'd', 'b'])
    assert list(sl) == ['a', 'b', 'c', 'd', 'e']
    assert len(sl) == 5

def test_init_with_negative_numbers():
    """Test initialization with negative numbers."""
    sl = SortedList([5, -2, 0, -10, 3])
    assert list(sl) == [-10, -2, 0, 3, 5]
    assert len(sl) == 5

def test_init_with_floats():
    """Test initialization with float values."""
    sl = SortedList([3.5, 1.2, 2.8, 4.1])
    assert list(sl) == [1.2, 2.8, 3.5, 4.1]
    assert len(sl) == 4

def test_init_offset_after_populated():
    """Test that _offset is initialized to 0 even after adding items."""
    sl = SortedList([3, 1, 2])
    assert sl._offset == 0

def test_init_from_generator():
    """Test initialization from generator."""

    def gen():
        yield 3
        yield 1
        yield 2
        yield 5
        yield 4
    sl = SortedList(gen())
    assert list(sl) == [1, 2, 3, 4, 5]
    assert len(sl) == 5

def test_init_with_none_explicit():
    """Test initialization with explicit None iterable."""
    sl = SortedList(None)
    assert list(sl) == []
    assert len(sl) == 0
