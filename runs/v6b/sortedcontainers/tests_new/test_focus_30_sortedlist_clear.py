from sortedcontainers import SortedList


def test_clear_empty_list():
    """Clearing an already empty list should remain empty."""
    sl = SortedList()
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []


def test_clear_non_empty_list():
    """Clearing a non-empty list should remove all values."""
    sl = SortedList([3, 1, 2])
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []


def test_clear_and_add_again():
    """After clear, we should be able to add values again."""
    sl = SortedList([1, 2, 3])
    sl.clear()
    sl.add(5)
    sl.add(1)
    assert len(sl) == 2
    assert list(sl) == [1, 5]


def test_clear_preserves_type():
    """After clear, the object should still be a SortedList."""
    sl = SortedList([1, 2, 3])
    sl.clear()
    assert isinstance(sl, SortedList)
    assert len(sl) == 0


def test_clear_after_update():
    """Clear should work correctly after update operation."""
    sl = SortedList([1, 2, 3])
    sl.update([4, 5, 6])
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []


def test_clear_after_add_multiple():
    """Clear should work correctly after multiple adds."""
    sl = SortedList()
    sl.add(1)
    sl.add(2)
    sl.add(3)
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []


def test_clear_after_remove():
    """Clear should work correctly after remove operation."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.remove(3)
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []


def test_clear_after_discard():
    """Clear should work correctly after discard operation."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(3)
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []


def test_clear_after_pop():
    """Clear should work correctly after pop operation."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.pop()
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []


def test_clear_preserves_sorted_order_after_add():
    """After clear and add, values should be sorted."""
    sl = SortedList([3, 1, 2])
    sl.clear()
    sl.add(2)
    sl.add(1)
    sl.add(3)
    assert list(sl) == [1, 2, 3]


def test_clear_with_duplicates():
    """Clear should remove all values including duplicates."""
    sl = SortedList([1, 1, 1, 2, 2, 3])
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []


def test_clear_with_empty_iterable():
    """Clear should work on list created from empty iterable."""
    sl = SortedList([])
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []


def test_clear_after_mul():
    """Clear should work correctly after multiplication."""
    sl = SortedList([1, 2])
    sl *= 3
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []