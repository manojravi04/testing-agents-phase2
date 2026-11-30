# line 538: reached by __contains__; documented result: item expired when timer() >= expires
# line 408: reached by TTLCache.__contains__; documented result: item expired when timer() >= expires
# line 546: reached by expire; documented result: item removed when timer() >= expires
# line 416: reached by expire; documented result: item removed when timer() >= expires

import pytest
from cachetools import TLRUCache, TTLCache


class FakeTimer:
    """Fake timer for testing expiration boundaries."""
    def __init__(self, start=0):
        self.current = start
    
    def __call__(self):
        return self.current
    
    def tick(self):
        self.current += 1






class TestConsistencyBetweenContainsAndGet:
    """Test that __contains__ and __getitem__ agree on expiration."""
    
    def test_tlrucache_contains_and_get_agree_at_boundary(self):
        """__contains__ and __getitem__ should both indicate expired at boundary."""
        timer = FakeTimer(0)
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 10, timer=timer)
        cache['key'] = 'value'
        for _ in range(10):
            timer.tick()
        # Both should indicate expired
        assert 'key' not in cache
        with pytest.raises(KeyError):
            cache['key']
    
    def test_ttlcache_contains_and_get_agree_at_boundary(self):
        """__contains__ and __getitem__ should both indicate expired at boundary."""
        timer = FakeTimer(0)
        cache = TTLCache(maxsize=10, ttl=10, timer=timer)
        cache['key'] = 'value'
        for _ in range(10):
            timer.tick()
        # Both should indicate expired
        assert 'key' not in cache
        with pytest.raises(KeyError):
            cache['key']




