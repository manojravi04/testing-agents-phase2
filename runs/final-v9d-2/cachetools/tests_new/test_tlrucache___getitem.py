# Test plan:
# line 546: reached by __getitem__ with existing key at expiration boundary; documented result: item is expired when timer() <= expires
# line 544: reached by __getitem__ with missing key; documented result: expired = False, then __missing__ is called

import pytest
from cachetools import TLRUCache


class FakeTimer:
    def __init__(self, start_time=0):
        self.time = start_time
    
    def __call__(self):
        return self.time
    
    def tick(self):
        self.time += 1


class TestTLRUCacheGetItem:
    """Tests for TLRUCache.__getitem__"""
    
    
    
    
    
    
    def test_getitem_expiration_boundary_at_zero(self):
        """When expires is 0, item should be expired immediately"""
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 0, timer=FakeTimer())
        cache[1] = 1
        cache.timer.time = 0
        # At 0 seconds, item should be expired (expires at 0)
        with pytest.raises(KeyError):
            cache[1]
    
    
    
