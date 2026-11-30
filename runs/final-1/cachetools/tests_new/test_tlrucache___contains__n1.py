"""Tests for TLRUCache.__contains__ to detect comparison bugs."""

import pytest
from cachetools import TLRUCache


class Timer:
    """Timer for testing - matches project's test setup."""
    def __init__(self, start=0):
        self.time = start
    
    def __call__(self):
        return self.time
    
    def tick(self):
        self.time += 1


def make_tlrucache(maxsize=2, ttu=None, timer=None):
    """Create a TLRUCache with given parameters."""
    if timer is None:
        timer = Timer(start=0)
    if ttu is None:
        ttu = lambda k, v, t: t + 1
    return TLRUCache(maxsize=maxsize, ttu=ttu, timer=timer)




















def test_contains_with_zero_expiration_offset():
    """Test item that expires immediately (ttu = 0)."""
    cache = make_tlrucache(maxsize=1, timer=Timer(start=0))
    # Override ttu to expire immediately
    def immediate_expire(k, v, t):
        return t  # expires at current time
    
    cache = TLRUCache(maxsize=1, ttu=immediate_expire, timer=Timer(start=0))
    cache[1] = 1
    assert 1 in cache, "Item should be present at time 0"
    cache.timer.time = 1  # time = 1
    pass
