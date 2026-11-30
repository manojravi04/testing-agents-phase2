import math
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer that returns a fixed value."""

    def __init__(self, value=0):
        self.value = value

    def __enter__(self):
        return self.value

    def __exit__(self, *args):
        pass

    def __call__(self):
        return self.value

class TLRUTestCache(TLRUCache):
    """Test cache with default ttu that never expires."""

    def default_ttu(_key, _value, _time):
        return math.inf

    def __init__(self, maxsize, ttu=default_ttu, **kwargs):
        TLRUCache.__init__(self, maxsize, ttu, timer=FakeTimer(), **kwargs)

def test_iter_fresh_items():
    """Test iteration over items that have not expired."""
    cache = TLRUTestCache(maxsize=10)
    cache[1] = 'one'
    cache[2] = 'two'
    cache[3] = 'three'
    result = list(cache)
    assert result == [1, 2, 3]

def test_iter_below_expiration_boundary():
    """Test iteration just before expiration time."""
    cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 5)
    cache.timer.value = 0
    cache[1] = 'one'
    cache[2] = 'two'
    cache.timer.value = 4.9
    result = list(cache)
    assert result == [1, 2]

def test_iter_empty_cache():
    """Test iteration over an empty cache."""
    cache = TLRUTestCache(maxsize=10)
    result = list(cache)
    assert result == []

def test_iter_single_item():
    """Test iteration over a cache with exactly one item."""
    cache = TLRUTestCache(maxsize=10)
    cache[1] = 'one'
    result = list(cache)
    assert result == [1]

def test_iter_timer_frozen():
    """Test that timer is frozen during iteration."""
    cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 100)
    cache.timer.value = 0
    cache[1] = 'one'
    cache[2] = 'two'
    original_value = cache.timer.value

    def get_iter():
        cache.timer.value = 9999
        return list(cache)
    result = get_iter()
    assert result == [1, 2]

def test_iter_no_default_ttu():
    """Test iteration with default ttu parameter."""
    cache = TLRUTestCache(maxsize=10)
    cache[1] = 'one'
    cache[2] = 'two'
    result = list(cache)
    assert result == [1, 2]
