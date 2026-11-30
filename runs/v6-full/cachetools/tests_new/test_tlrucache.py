"""Tests for TLRUCache that detect bugs in the implementation.

Bugs to detect:
- line 524: return self.expires < other.expires - could be >
- line 538: return self.timer() < item.expires - could be <=
- line 544: expired = False - could be True
- line 546: expired = not (self.timer() <= item.expires) - could be <
- line 555: if not (time <= expires): - could be <
- line 562: self.__getitem(key).removed = True - could be False
- line 574: if not (time <= item.expires): - could be <
- line 581: if time < curr.expires or not curr.removed: - could be <= or >
- line 594: if time is not None: - could be is
- line 599: if len(order) > len(items) * 2: - could be various changes
- line 600: if not item.removed - could be (removed)
- line 605: if time < order[0].expires - could be <=
"""

import math
import pytest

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

class TLRUTestCache(TLRUCache):
    """Test cache that uses a fake timer."""
    def default_ttu(_key, _value, _time):
        return math.inf

    def __init__(self, maxsize, ttu=default_ttu, **kwargs):
        TLRUCache.__init__(self, maxsize, ttu, timer=Timer(), **kwargs)


def test_getitem_expired_item():
    """Test that __getitem__ raises KeyError for expired items.
    
    From documentation: Items that expire because they have exceeded their
    time-to-use will be no longer accessible.
    """
    cache = TLRUTestCache(maxsize=2, ttu=lambda k, v, t: t + 1)
    cache[1] = 1  # expires at time 1
    cache.timer.tick()  # time = 2
    with pytest.raises(KeyError):
        cache[1]





def test_expire_with_none_time():
    """Test that expire() with None time uses current timer.
    
    From source: if time is not None: time = self.timer()
    """
    cache = TLRUTestCache(maxsize=2, ttu=lambda k, v, t: t + 1)
    cache[1] = 1  # expires at time 1
    cache.timer.tick()  # time = 2
    # expire() should use current time (2)
    expired = cache.expire()
    assert len(expired) == 1
    assert expired[0][0] == 1












def test_delitem_at_exact_expiration():
    """Test that __delitem__ works when time equals expires.
    
    From source: if not (time <= item.expires): raise KeyError
    """
    cache = TLRUTestCache(maxsize=2, ttu=lambda k, v, t: t + 1)
    cache[1] = 1  # expires at time 1
    cache.timer.tick()  # time = 2
    # At time 2, item with expires=1 should raise KeyError
    with pytest.raises(KeyError):
        del cache[1]


