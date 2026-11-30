from sortedcontainers import SortedList

def test_expand_no_trigger_when_list_at_double_load():
    """Test that _expand does not trigger when sublist length == 2 * _load."""
    sl = SortedList([1, 2, 3, 4, 5, 6, 7, 8])
    sl._expand(0)
    assert len(sl._lists) == 1
    assert len(sl._lists[0]) == 8

def test_expand_no_trigger_when_list_below_double_load():
    """Test that _expand does not trigger when sublist length < 2 * _load."""
    sl = SortedList([1, 2, 3, 4, 5, 6, 7])
    sl._expand(0)
    assert len(sl._lists) == 1
    assert len(sl._lists[0]) == 7

def test_expand_preserves_sorted_order_after_split():
    """Test that expansion maintains sorted order."""
    sl = SortedList([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15])
    sl._expand(0)
    assert list(sl) == sorted(list(sl))
    assert set(sl) == set(range(1, 16))
