"""Tests for SortedList._build_index focusing on unchecked lines and boundaries."""
import pytest
from sortedcontainers import SortedList

def test_build_index_empty():
    """Test _build_index with empty sorted list (len(row0) == 0)."""
    sl = SortedList()
    sl._build_index()
    assert sl._index == []
    assert sl._offset == 0

def test_build_index_single_element():
    """Test _build_index with single element (len(row0) == 1)."""
    sl = SortedList([1])
    sl._build_index()
    assert sl._index == [1]
    assert sl._offset == 0

def test_build_index_via_add():
    """Test _build_index is called through public add method."""
    sl = SortedList()
    sl.add(1)
    sl.add(2)
    sl.add(3)
    assert sl._index is not None
    assert sl._offset is not None
    assert sl == [1, 2, 3]

def test_build_index_via_update():
    """Test _build_index is called through public update method."""
    sl = SortedList()
    sl.update([3, 1, 2])
    assert sl._index is not None
    assert sl._offset is not None
    assert sl == [1, 2, 3]

def test_build_index_via_multiple_add():
    """Test _build_index with multiple adds reaching different boundary conditions."""
    sl = SortedList()
    sl.add(1)
    sl.add(2)
    sl.add(3)
    sl.add(4)
    sl.add(5)
    assert sl._index is not None
    assert sl._offset is not None
    assert sl == [1, 2, 3, 4, 5]
