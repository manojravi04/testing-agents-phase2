# Plan of tests for TLRUCache bugs:
# line 524: _Item.__lt__ uses <; test ordering of items by expiration time
# line 538: __contains__ uses <; test item expiring exactly at current time
# line 544: __getitem__ sets expired=False; test when item is expired
# line 546: __getitem__ uses <=; test item expiring exactly at current time
# line 555: __setitem__ uses <=; test item expiring exactly at current time
# line 562: __setitem__ sets removed=True; test that removed flag is set
# line 574: __delitem__ uses <=; test item expiring exactly at current time
# line 581: __iter__ uses <; test iteration at exact expiration time
# line 594: expire uses is not None; test when time is None vs provided
# line 599: expire uses > 2; test heap cleanup threshold
# line 600: expire filters out removed items; test that removed items are filtered
# line 605: expire uses <; test at exact expiration time

import unittest
from cachetools import TLRUCache

class FakeTimer:
    def __init__(self, auto=False):
        self.auto = auto
        self.time = 0

    def __call__(self):
        if self.auto:
            self.time += 1
        return self.time

    def tick(self):
        self.time += 1

class TLRUTestCache(TLRUCache):
    def __init__(self, maxsize, ttu=lambda k, v, t: t + 100, **kwargs):
        TLRUCache.__init__(self, maxsize, ttu, timer=FakeTimer(), **kwargs)

class TestTLRUCache(unittest.TestCase):
    Cache = TLRUTestCache






    def test_expire_with_none_time(self):
        """Test expire() with time=None uses current timer.
        Documentation: if time is None, use self.timer().
        """
        cache = self.Cache(maxsize=2)
        cache[1] = 1
        # expire with None should use current time
        expired = cache.expire()  # time=None
        # should return empty list as item not expired yet
        self.assertEqual(expired, [])








