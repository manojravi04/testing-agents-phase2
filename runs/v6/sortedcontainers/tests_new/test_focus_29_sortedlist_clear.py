from sortedcontainers import SortedList
import pytest


def test_clear_empty_list():
    """Clear on an empty list should work without error."""
    sl = SortedList()
    sl.clear()
    assert len(sl) == 0


def test_clear_single_item():
    """Clear on a list with one item should remove it."""
    sl = SortedList([1])
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []


def test_clear_multiple_items():
    """Clear on a list with multiple items should remove all."""
    sl = SortedList([3, 1, 2])
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []


def test_clear_with_duplicates():
    """Clear on a list with duplicate values should remove all."""
    sl = SortedList([1, 1, 1, 1])
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []


def test_clear_preserves_type():
    """Clear should preserve the SortedList type."""
    sl = SortedList([5, 4, 3, 2, 1])
    sl.clear()
    assert isinstance(sl, SortedList)
    assert len(sl) == 0


def test_clear_after_add():
    """Clear should work after adding items."""
    sl = SortedList()
    sl.add(1)
    sl.add(2)
    sl.add(3)
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []


def test_clear_after_update():
    """Clear should work after updating with multiple items."""
    sl = SortedList()
    sl.update([10, 20, 30, 40, 50])
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []


def test_clear_after_add_then_update():
    """Clear should work after adding then updating."""
    sl = SortedList()
    sl.add(1)
    sl.update([2, 3, 4])
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []


def test_clear_then_add_again():
    """After clear, should be able to add items again."""
    sl = SortedList([1, 2, 3])
    sl.clear()
    sl.add(1)
    sl.add(2)
    sl.add(3)
    assert len(sl) == 3
    assert list(sl) == [1, 2, 3]


def test_clear_with_string_values():
    """Clear should work with string values."""
    sl = SortedList(['z', 'a', 'm'])
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []


def test_clear_with_numeric_values():
    """Clear should work with numeric values."""
    sl = SortedList([10.5, 2.5, 100.5])
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []


def test_clear_count_after_clear():
    """Count should return 0 after clear."""
    sl = SortedList([1, 1, 1, 2, 2, 2])
    sl.clear()
    assert sl.count(1) == 0
    assert sl.count(2) == 0


def test_clear_index_after_clear():
    """Index should raise ValueError after clear (no items)."""
    sl = SortedList([1, 2, 3])
    sl.clear()
    with pytest.raises(ValueError):
        sl.index(1)