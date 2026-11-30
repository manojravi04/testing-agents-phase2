import pytest
from sortedcontainers import SortedList

def test_add_many_elements_sorted():
    """Test adding many elements in sorted order."""
    sl = SortedList()
    sl.add(1)
    sl.add(2)
    sl.add(3)
    sl.add(4)
    sl.add(5)
    assert list(sl) == [1, 2, 3, 4, 5]
    assert sl._len == 5

def test_add_many_elements_unsorted():
    """Test adding many elements in unsorted order."""
    sl = SortedList()
    sl.add(5)
    sl.add(3)
    sl.add(1)
    sl.add(4)
    sl.add(2)
    assert list(sl) == [1, 2, 3, 4, 5]
    assert sl._len == 5

def test_add_duplicate_values():
    """Test adding duplicate values."""
    sl = SortedList()
    sl.add(5)
    sl.add(5)
    sl.add(5)
    assert list(sl) == [5, 5, 5]
    assert sl._len == 3

def test_add_mixed_values():
    """Test adding various mixed values."""
    sl = SortedList()
    sl.add(10)
    sl.add(5)
    sl.add(15)
    sl.add(1)
    sl.add(20)
    sl.add(10)
    assert list(sl) == [1, 5, 10, 10, 15, 20]
    assert sl._len == 6

def test_add_negative_values():
    """Test adding negative values."""
    sl = SortedList()
    sl.add(-5)
    sl.add(-1)
    sl.add(0)
    sl.add(1)
    sl.add(5)
    assert list(sl) == [-5, -1, 0, 1, 5]
    assert sl._len == 5

def test_add_float_values():
    """Test adding float values."""
    sl = SortedList()
    sl.add(1.5)
    sl.add(0.5)
    sl.add(2.5)
    assert list(sl) == [0.5, 1.5, 2.5]
    assert sl._len == 3

def test_add_many_times():
    """Test adding many times to ensure structure stays correct."""
    sl = SortedList()
    for i in range(100):
        sl.add(i)
    assert list(sl) == list(range(100))
    assert sl._len == 100

def test_add_single_element_list():
    """Test adding to a single-element list."""
    sl = SortedList()
    sl.add(5)
    sl.add(3)
    sl.add(7)
    assert list(sl) == [3, 5, 7]
    assert sl._len == 3
