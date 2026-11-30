from sortedcontainers import SortedList


def test_clear_empty_list():
    """Clearing an empty list should remain empty."""
    sl = SortedList()
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []


def test_clear_single_element():
    """Clearing a list with one element should result in empty list."""
    sl = SortedList([1])
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []


def test_clear_multiple_elements():
    """Clearing a list with multiple elements should result in empty list."""
    sl = SortedList([3, 1, 4, 1, 5, 9, 2, 6])
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []


def test_clear_then_add():
    """After clearing, adding elements should work correctly."""
    sl = SortedList([5, 3, 1])
    sl.clear()
    sl.add(1)
    sl.add(2)
    sl.add(3)
    assert list(sl) == [1, 2, 3]


def test_clear_then_add_many():
    """After clearing, adding many elements should work correctly."""
    sl = SortedList(range(100))
    sl.clear()
    for i in range(100):
        sl.add(i)
    assert len(sl) == 100
    assert list(sl) == list(range(100))


def test_clear_with_duplicates():
    """Clearing a list with duplicates should remove all of them."""
    sl = SortedList([1, 1, 1, 2, 2, 3])
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []


def test_clear_with_key():
    """Clearing a list with a key function should work correctly."""
    sl = SortedList([3, 1, 2], key=lambda x: -x)
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []


def test_clear_then_iterate():
    """After clearing and re-adding, iteration should start from beginning."""
    sl = SortedList([1, 2, 3])
    sl.clear()
    sl.add(1)
    sl.add(2)
    sl.add(3)
    # All elements should be accessible
    assert sl[0] == 1
    assert sl[1] == 2
    assert sl[2] == 3
    # Check all elements via iteration
    items = list(sl)
    assert len(items) == 3
    assert items == [1, 2, 3]