"""Tests for TLRUCache.__delitem__ to detect boundary bugs in expiration logic.

Bug at line 574: `if not (time <= item.expires):` should be `if not (time < item.expires):`
This means items should be considered expired when time == expires (not just time > expires).
"""

import pytest
from cachetools import TLRUCache


class FakeTimer:
    """Fake timer that returns a fixed value."""
    def __init__(self, value):
        self.value = value
    
    def __call__(self):
        return self.value


class AutoTimer:
    """Fake timer that auto-increments on each call."""
    def __init__(self, start=0):
        self.value = start
    
    def __call__(self):
        result = self.value
        self.value += 1
        return result


def make_tlrucache(maxsize=3, ttu=None, timer=None):
    """Create a TLRUCache with a fake timer."""
    if ttu is None:
        ttu = lambda k, v, t: t + 100
    if timer is None:
        timer = FakeTimer(0)
    return TLRUCache(maxsize=maxsize, ttu=ttu, timer=timer)








def test_delitem_multiple_items_boundary():
    """Test __delitem__ with multiple items - verify boundary behavior.
    
    When time equals one item's expiration time, that item should raise KeyError
    while others remain accessible.
    """
    timer = AutoTimer(0)
    cache = make_tlrucache(maxsize=3, timer=timer)
    
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3
    
    timer.value = 100  # Item 1 expires at time 100
    
    # Item 1 should be expired (time == expires)
    with pytest.raises(KeyError):
        del cache[1]
    
    # Items 2 and 3 should still be valid
    assert 2 in cache
    assert 3 in cache


def test_delitem_all_expired():
    """Test __delitem__ when all items are expired.
    
    All items should raise KeyError when deleted.
    """
    timer = AutoTimer(0)
    cache = make_tlrucache(maxsize=3, timer=timer)
    
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3
    
    timer.value = 100  # All items expired
    
    assert len(cache) == 3
    
    with pytest.raises(KeyError):
        del cache[1]
    with pytest.raises(KeyError):
        del cache[2]
    with pytest.raises(KeyError):
        del cache[3]






