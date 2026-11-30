from sortedcontainers import SortedList

def test_contains_empty_list():
    """Test that empty list returns False for any value."""
    sl = SortedList()
    assert 5 not in sl
    assert 'a' not in sl
    assert 0 not in sl
    assert -1 not in sl
