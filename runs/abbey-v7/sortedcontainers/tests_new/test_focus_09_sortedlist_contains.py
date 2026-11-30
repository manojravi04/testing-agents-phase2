from sortedcontainers import SortedList


def test_empty_sortedList_contains_true():
    """Test that empty SortedList correctly returns False for any value."""
    sl = SortedList()
    assert 1 not in sl
    assert "a" not in sl
    assert 0 not in sl
    assert sl == []


def test_empty_sortedList_contains_false():
    """Test that empty SortedList correctly returns False for any value."""
    sl = SortedList()
    assert 1 not in sl
    assert 0 not in sl


def test_sortedList_contains_value_exists():
    """Test that SortedList correctly returns True for values that exist."""
    sl = SortedList([1, 2, 3, 4, 5])
    assert 3 in sl
    assert 1 in sl
    assert 5 in sl


def test_sortedList_contains_value_not_exists():
    """Test that SortedList correctly returns False for values that don't exist."""
    sl = SortedList([1, 2, 3, 4, 5])
    assert 0 not in sl
    assert 6 not in sl
    assert 2.5 not in sl


def test_sortedList_contains_with_duplicates():
    """Test that SortedList correctly handles duplicate values."""
    sl = SortedList([1, 1, 1, 2, 2, 3])
    assert 1 in sl
    assert 2 in sl
    assert 3 in sl


def test_sortedList_contains_empty_list():
    """Test contains on newly created empty SortedList."""
    sl = SortedList()
    assert len(sl) == 0
    assert 0 not in sl
    assert 1 not in sl


def test_sortedList_contains_single_element():
    """Test contains with a single element list."""
    sl = SortedList([42])
    assert 42 in sl
    assert 41 not in sl
    assert 43 not in sl


def test_sortedList_contains_after_add():
    """Test contains after adding values."""
    sl = SortedList()
    sl.add(5)
    assert 5 in sl
    assert 4 not in sl
    assert 6 not in sl
    sl.add(3)
    assert 3 in sl
    assert 5 in sl
    assert 4 not in sl