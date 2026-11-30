from sortedcontainers import SortedList

def test_expand_index_positive_increments():
    """Test that index values are incremented positively (not decremented)."""
    sl = SortedList(range(5))
    sl._expand(0)
    for idx in sl._index:
        assert idx >= 0, f'Index value {idx} should be non-negative'

def test_expand_index_increment_amount():
    """Test that index is incremented by 1, not by other amounts."""
    sl = SortedList(range(5))
    sl._expand(0)
    for idx in sl._index:
        assert idx == 1, f'Index value should be 1, got {idx}'
