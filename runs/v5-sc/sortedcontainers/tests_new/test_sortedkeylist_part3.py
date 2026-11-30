import pytest
from sortedcontainers.sortedlist import SortedKeyList


class Timer:
    """Fake timer for TTL testing."""
    def __init__(self):
        self.ticks = 0
    
    def tick(self):
        self.ticks += 1






















def test_index_loc_gt_stop_boundary():
    """Test index when loc > stop (break condition).
    
    From the index method: `elif loc > stop: break`.
    This should break when loc > stop, not loc >= stop.
    """
    sl = SortedKeyList([1, 2, 3, 4, 5])
    # With stop=2, loc=3 should break (loc > stop)
    assert sl.index(4, stop=2) == 3






















