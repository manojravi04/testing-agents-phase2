import pytest
from sortedcontainers.sortedlist import SortedList




def test_delete_below_load_factor_half():
    """Test deletion when list has less than half the load factor after deletion.
    
    Documentation: Combines lists that are less than half the load level.
    When a list has less than half the load factor items after deletion,
    it SHOULD be combined.
    """
    sl = SortedList(range(500))
    assert len(sl._lists) == 1
    assert len(sl._lists[0]) == 500
    
    sl.remove(250)  # Delete the middle element
    # After deletion, list has 499 items, which is less than half of DEFAULT_LOAD_FACTOR (1000)
    # Since 499 IS less than 500, the list SHOULD be combined
    assert len(sl._lists) == 0
















