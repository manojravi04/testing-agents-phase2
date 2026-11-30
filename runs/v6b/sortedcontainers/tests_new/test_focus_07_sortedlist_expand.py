from sortedcontainers import SortedList
import pytest

def test_expand_empty_list():
    """Test expansion behavior with empty list."""
    sl = SortedList()
    sl.add(0)
    sl.add(1)
    sl.add(2)
    sl.add(3)
    sl.add(4)
    sl.add(5)
    sl.add(6)
    sl.add(7)
    assert len(sl._lists) >= 1

def test_expand_with_duplicates():
    """Test expansion with duplicate values."""
    sl = SortedList()
    for _ in range(10):
        sl.add(5)
    assert sl.count(5) == 10

def test_expand_sorted_order():
    """Test that sorted order is maintained after expansion."""
    sl = SortedList()
    for i in range(100):
        sl.add(i)
    assert sl == list(range(100))

def test_expand_with_negative_values():
    """Test expansion with negative values."""
    sl = SortedList()
    for i in range(-20, 20):
        sl.add(i)
    assert sl == list(range(-20, 20))
