from sortedcontainers import SortedList


def test_discard_existing_value():
    """Discarding an existing value should remove it."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(3)
    assert sl == [1, 2, 4, 5]


def test_discard_nonexistent_value():
    """Discarding a non-existent value should do nothing."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(10)
    assert sl == [1, 2, 3, 4, 5]


def test_discard_empty_list():
    """Discarding from an empty list should do nothing."""
    sl = SortedList()
    sl.discard(5)
    assert sl == []


def test_discard_duplicate_values():
    """Discarding one instance of a duplicate value should remove only one."""
    sl = SortedList([1, 1, 1, 2])
    sl.discard(1)
    assert sl == [1, 1, 2]


def test_discard_multiple_times():
    """Discarding the same value multiple times should work."""
    sl = SortedList([1, 1, 1])
    sl.discard(1)
    sl.discard(1)
    sl.discard(1)
    assert sl == []


def test_discard_at_beginning():
    """Discarding a value at the beginning should work."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(1)
    assert sl == [2, 3, 4, 5]


def test_discard_at_end():
    """Discarding a value at the end should work."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(5)
    assert sl == [1, 2, 3, 4]


def test_discard_single_element():
    """Discarding the only element should empty the list."""
    sl = SortedList([42])
    sl.discard(42)
    assert sl == []


def test_discard_with_strings():
    """Discarding a string value should work."""
    sl = SortedList(['e', 'a', 'c', 'd', 'b'])
    sl.discard('c')
    assert sl == ['a', 'b', 'd', 'e']


def test_discard_with_negative_values():
    """Discarding negative values should work."""
    sl = SortedList([-5, -2, 0, 3, 7])
    sl.discard(-2)
    assert sl == [-5, 0, 3, 7]