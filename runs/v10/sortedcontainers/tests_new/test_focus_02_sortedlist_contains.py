from sortedcontainers import SortedList

def test_empty_list_contains_false():
    """Empty list should not contain any value."""
    sl = SortedList()
    assert 1 not in sl
    assert 'a' not in sl
    assert sl._maxes == []
    assert sl._lists == []

def test_list_with_one_element_not_contains():
    """Single element list should not contain other elements."""
    sl = SortedList([42])
    assert 41 not in sl
    assert 43 not in sl
    assert 0 not in sl
    assert 100 not in sl

def test_contains_value_just_past_end():
    """Value just past the end of the sorted list."""
    sl = SortedList([1, 2, 3, 4, 5])
    assert 6 not in sl
    assert 5.5 not in sl
    assert 100 not in sl

def test_contains_value_just_before_start():
    """Value just before the start of the sorted list."""
    sl = SortedList([1, 2, 3, 4, 5])
    assert 0 not in sl
    assert -1 not in sl

def test_contains_after_clear():
    """Contains check after clear operation."""
    sl = SortedList([1, 2, 3])
    sl.clear()
    assert 1 not in sl
    assert 2 not in sl
    assert 3 not in sl
    assert sl._maxes == []
    assert sl._lists == []
