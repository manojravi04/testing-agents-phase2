"""Tests for SortedList._expand focusing on mutation analysis lines.

Tests the boundary conditions and index updates that existing tests miss.
"""
from sortedcontainers import SortedList

def test_expand_does_not_trigger_at_exact_boundary():
    """Test that expansion does NOT happen at exactly 2*load."""
    sl = SortedList()
    for i in range(256):
        sl.add(i)
    assert len(sl._lists) == 1

def test_expand_with_single_element():
    """Test expansion with minimal data."""
    sl = SortedList([1])
    sl._expand(0)
    assert len(sl._lists) == 1
    assert sl[0] == 1

def test_expand_multiple_times():
    """Test that multiple expansions maintain correctness."""
    sl = SortedList()
    for i in range(260):
        sl.add(i)
    assert len(sl) == 260
    for i in range(260, 520):
        sl.add(i)
    assert len(sl) == 520
    assert sl[0] == 0
    assert sl[-1] == 519

def test_expand_with_duplicates():
    """Test expansion preserves duplicates correctly."""
    sl = SortedList()
    for _ in range(300):
        sl.add(1)
    assert len(sl) == 300
    assert all((x == 1 for x in sl))
    assert sl.count(1) == 300
