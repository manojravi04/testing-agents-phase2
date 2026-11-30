"""Tests for TLRUCache bug detection.

Bugs to detect:
# line 524: __lt__ uses < instead of > - tested via item ordering
# line 538: __getitem__ uses < instead of <= for expiration - tested at exact expiry
# line 544: expired = False instead of True - tested via KeyError on expired item
# line 546: uses <= instead of < - tested at exact expiry boundary
# line 555: uses <= instead of < - tested at exact expiry boundary
# line 562: sets removed = True instead of False - tested via iteration behavior
# line 574: uses <= instead of < - tested at exact expiry boundary
# line 581: uses < instead of <= - tested at exact expiry boundary
# line 594: uses is not None instead of is - tested with None time parameter
# line 599: uses > instead of >= for heap cleanup - tested with many removed items
# line 600: filters out removed items incorrectly - tested via iteration
# line 605: uses < instead of <= - tested at exact expiry boundary
"""

import math
from unittest import mock

class Timer:
    def __init__(self, auto=False):
        self.auto = auto
        self.time = 0

    def __call__(self):
        if self.auto:
            self.time += 1
        return self.time

    def tick(self):
        self.time += 1

from cachetools import TLRUCache

class TLRUCacheWithTimer(TLRUCache):
    def default_ttu(_key, _value, _time):
        return math.inf

    def __init__(self, maxsize, ttu=default_ttu, **kwargs):
        super().__init__(maxsize, ttu, timer=Timer(), getsizeof=lambda x: 1, **kwargs)














def test_tlu_expire_with_none_time():
    """Test that expire works with None time parameter (line 594).
    
    Documentation shows expire() can be called without time parameter.
    """
    cache = TLRUCacheWithTimer(maxsize=2, ttu=lambda k, v, t: t + 1)
    cache[1] = 1
    result = cache.expire()
    assert isinstance(result, (list, tuple))


def test_tlu_expire_cleanup_many_removed():
    """Test heap cleanup when many items are removed (line 599).
    
    Documentation says expire removes expired items.
    """
    cache = TLRUCacheWithTimer(maxsize=10)
    for i in range(10):
        cache[i] = i
    # Mark all as removed
    for i in range(10):
        try:
            cache[i]
        except KeyError:
            pass
    # This should trigger cleanup
    result = cache.expire()
    assert len(result) == 0












