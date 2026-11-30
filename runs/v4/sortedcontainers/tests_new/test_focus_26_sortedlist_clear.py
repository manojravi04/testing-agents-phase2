from sortedcontainers import SortedList


def test_clear_empty_list():
    """Clearing an already empty list should remain empty."""
    sl = SortedList()
    sl.clear()
    assert len(sl) == 0


def test_clear_non_empty_list():
    """Clearing a non-empty list should remove all elements."""
    sl = SortedList([3, 1, 2])
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []


def test_clear_then_add():
    """After clearing, adding elements should work correctly."""
    sl = SortedList([3, 1, 2])
    sl.clear()
    sl.add(5)
    sl.add(1)
    sl.add(3)
    assert list(sl) == [1, 3, 5]


def test_clear_then_update():
    """After clearing, updating should work correctly."""
    sl = SortedList([3, 1, 2])
    sl.clear()
    sl.update([5, 1, 3, 2])
    assert list(sl) == [1, 2, 3, 5]


def test_clear_preserves_type():
    """After clearing, the object should still be a SortedList."""
    sl = SortedList([3, 1, 2])
    sl.clear()
    assert isinstance(sl, SortedList)
    assert len(sl) == 0


def test_clear_with_duplicates():
    """Clearing a list with duplicates should remove all of them."""
    sl = SortedList([1, 1, 1, 2, 2])
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []


def test_clear_with_comparable_mixed_types():
    """Clearing a list with comparable mixed types should work."""
    # Only use types that can be compared (all strings)
    sl = SortedList(['c', 'a', 'b'])
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []


def test_clear_after_pop():
    """Clearing after pop operations should work correctly."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.pop()
    sl.pop()
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []


def test_clear_after_remove():
    """Clearing after remove operations should work correctly."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.remove(3)
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []


def test_clear_after_discard():
    """Clearing after discard operations should work correctly."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(3)
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []


def test_clear_after_index_access():
    """Clearing after index access should work correctly."""
    sl = SortedList([1, 2, 3, 4, 5])
    _ = sl[0]
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []


def test_clear_with_key_function():
    """Clearing a SortedList with a key function should work."""
    def key_func(x):
        return x % 2
    sl = SortedList([1, 2, 3, 4, 5], key=key_func)
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []


def test_clear_single_element():
    """Clearing a list with exactly one element should work."""
    sl = SortedList([42])
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []


def test_clear_after_multiple_operations():
    """Clearing after multiple operations should reset state properly."""
    sl = SortedList([3, 1, 2])
    sl.add(5)
    sl.remove(1)
    sl.discard(3)
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []