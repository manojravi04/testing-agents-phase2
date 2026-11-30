from sortedcontainers import SortedKeyList
from operator import neg

def test_discard_value_not_in_list():
    """Test discard when value is not a member - doc says 'do nothing'."""
    sl = SortedKeyList([1, 2, 3])
    sl.discard(5)
    assert list(sl) == [1, 2, 3]

def test_discard_value_in_middle():
    """Test discard when value is in the middle of the list."""
    sl = SortedKeyList([1, 2, 3, 4, 5])
    sl.discard(3)
    assert list(sl) == [1, 2, 4, 5]

def test_discard_after_add_operations():
    """Test discard after multiple add operations."""
    sl = SortedKeyList()
    sl.add(1)
    sl.add(2)
    sl.add(3)
    sl.discard(2)
    assert list(sl) == [1, 3]
    assert len(sl) == 2
