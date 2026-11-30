# -*- coding: utf-8 -*-

from .context import sortedcontainers
from sortedcontainers import SortedList
import pytest

def test_add_single_value():
    """Test that add correctly inserts a single value in sorted order."""
    sl = SortedList()
    sl.add(3)
    sl.add(1)
    sl.add(2)
    assert list(sl) == [1, 2, 3]

def test_add_empty_list():
    """Test that add works on an empty sorted list."""
    sl = SortedList()
    sl.add(5)
    assert list(sl) == [5]

def test_add_duplicates():
    """Test that add allows duplicate values."""
    sl = SortedList()
    sl.add(1)
    sl.add(1)
    sl.add(1)
    assert list(sl) == [1, 1, 1]

def test_add_large_values():
    """Test that add works with large values."""
    sl = SortedList()
    sl.add(10**9)
    sl.add(10**8)
    sl.add(10**7)
    assert list(sl) == [10**7, 10**8, 10**9]

def test_add_negative_values():
    """Test that add works with negative values."""
    sl = SortedList()
    sl.add(-3)
    sl.add(-1)
    sl.add(-2)
    assert list(sl) == [-3, -2, -1]

def test_add_mixed_values():
    """Test that add works with mixed positive and negative values."""
    sl = SortedList()
    sl.add(-10)
    sl.add(0)
    sl.add(10)
    assert list(sl) == [-10, 0, 10]

def test_add_float_values():
    """Test that add works with float values."""
    sl = SortedList()
    sl.add(1.5)
    sl.add(0.5)
    sl.add(2.5)
    assert list(sl) == [0.5, 1.5, 2.5]

def test_add_string_values():
    """Test that add works with string values."""
    sl = SortedList()
    sl.add('z')
    sl.add('a')
    sl.add('m')
    assert list(sl) == ['a', 'm', 'z']

def test_add_many_values():
    """Test that add works with many values."""
    sl = SortedList()
    for i in range(10000):
        sl.add(i)
    assert list(sl) == list(range(10000))
