import pytest
from sortedcontainers import SortedKeyList

def test_expand_triggers_on_double_load():
    """Test that _expand is triggered when sublist exceeds double load factor."""
    sl = SortedKeyList(key=lambda x: x)
    sl._load = 3
    sl._reset(3)
    for i in range(7):
        sl.add(i)
    assert len(sl._lists) >= 2

def test_expand_with_empty_list():
    """Test expansion behavior with an initially empty list."""
    sl = SortedKeyList(key=lambda x: x)
    sl._load = 2
    sl._reset(2)
    for i in range(5):
        sl.add(i)
    assert list(sl) == [0, 1, 2, 3, 4]

def test_expand_with_key_function():
    """Test expansion works correctly with a key function."""
    sl = SortedKeyList(key=lambda x: x % 3)
    sl._load = 2
    sl._reset(2)
    for i in range(8):
        sl.add(i)
    result = list(sl)
    assert result == sorted(range(8), key=lambda x: x % 3)

def test_expand_index_traversal():
    """Test that index is properly updated during expansion traversal."""
    sl = SortedKeyList(key=lambda x: x)
    sl._load = 2
    sl._reset(2)
    for i in range(10):
        sl.add(i)
    assert list(sl) == list(range(10))

def test_expand_multiple_operations():
    """Test expansion after multiple add operations."""
    sl = SortedKeyList(key=lambda x: x)
    sl._load = 3
    sl._reset(3)
    sl.add(0)
    sl.add(1)
    sl.add(2)
    sl.add(3)
    sl.add(4)
    sl.add(5)
    sl.add(6)
    sl.add(7)
    sl.add(8)
    assert list(sl) == list(range(9))

def test_expand_boundary_at_exact_limit():
    """Test behavior at the exact load*2 boundary."""
    sl = SortedKeyList(key=lambda x: x)
    sl._load = 3
    sl._reset(3)
    for i in range(6):
        sl.add(i)
    assert list(sl) == list(range(6))

def test_expand_boundary_just_over_limit():
    """Test behavior just over the load*2 boundary."""
    sl = SortedKeyList(key=lambda x: x)
    sl._load = 3
    sl._reset(3)
    for i in range(7):
        sl.add(i)
    assert list(sl) == list(range(7))
