from operator import neg
from sortedcontainers import SortedKeyList
import pytest


def test_update_empty_iterable():
    """Test that update with empty iterable does nothing."""
    skl = SortedKeyList(key=neg)
    skl.update([])
    assert list(skl) == []


def test_update_single_element():
    """Test update with single element."""
    skl = SortedKeyList(key=neg)
    skl.update([5])
    assert list(skl) == [5]


def test_update_multiple_elements():
    """Test update with multiple elements, matching docstring example."""
    skl = SortedKeyList(key=neg)
    skl.update([3, 1, 2])
    # With neg key: 3->-3, 1->-1, 2->-2, sorted descending: 3, 2, 1
    assert list(skl) == [3, 2, 1]


def test_update_existing_list():
    """Test update on existing non-empty list."""
    skl = SortedKeyList(key=neg)
    skl.update([10, 20])
    skl.update([5, 15])
    # With neg key: 10->-10, 20->-20, 5->-5, 15->-15
    # Sorted descending: 20, 15, 10, 5
    assert list(skl) == [20, 15, 10, 5]


def test_update_with_duplicates():
    """Test update preserves duplicates."""
    skl = SortedKeyList(key=neg)
    skl.update([5, 5, 5])
    assert list(skl) == [5, 5, 5]
    assert skl.count(5) == 3


def test_update_preserves_order():
    """Test that update maintains sorted order."""
    skl = SortedKeyList(key=neg)
    skl.update([1, 5, 3, 2, 4])
    # With neg key, should be sorted descending
    assert list(skl) == [5, 4, 3, 2, 1]


def test_update_large_batch():
    """Test update with many elements to trigger boundary condition."""
    skl = SortedKeyList(key=neg)
    # Add 100 elements first
    skl.update(range(100))
    # Now update with 26 elements: 26 * 4 = 104 >= 100, should trigger merge
    skl.update(range(26))
    # Total should be 126 elements, sorted descending
    assert len(skl) == 126
    assert list(skl)[:3] == [125, 124, 123]
    assert list(skl)[-3:] == [0, -1, -2]


def test_update_small_batch():
    """Test update with few elements that won't trigger merge."""
    skl = SortedKeyList(key=neg)
    # Add 100 elements first
    skl.update(range(100))
    # Update with 25 elements: 25 * 4 = 100 >= 100, triggers merge
    # Update with 24 elements: 24 * 4 = 96 < 100, no merge
    skl.update(range(24))
    # Total should be 124 elements, sorted descending
    assert len(skl) == 124
    assert list(skl)[:3] == [123, 122, 121]
    assert list(skl)[-3:] == [-3, -4, -5]


def test_update_with_zero():
    """Test update with zero value."""
    skl = SortedKeyList(key=neg)
    skl.update([0])
    assert list(skl) == [0]


def test_update_with_negative_values():
    """Test update with negative values."""
    skl = SortedKeyList(key=neg)
    skl.update([-1, -2, -3])
    # With neg key: -1->1, -2->2, -3->3, sorted descending: -1, -2, -3
    assert list(skl) == [-1, -2, -3]


def test_update_many_times():
    """Test multiple updates in sequence."""
    skl = SortedKeyList(key=neg)
    skl.update([100])
    skl.update([50])
    skl.update([75])
    # Should be sorted: 100, 75, 50
    assert list(skl) == [100, 75, 50]


def test_update_from_generator():
    """Test update with generator."""
    skl = SortedKeyList(key=neg)
    skl.update(x for x in [1, 3, 2])
    assert list(skl) == [3, 2, 1]


def test_update_empty_list_after_add():
    """Test update on list that was cleared."""
    skl = SortedKeyList(key=neg)
    skl.update([10, 20, 30])
    skl.clear()
    skl.update([5, 15, 25])
    assert list(skl) == [25, 15, 5]