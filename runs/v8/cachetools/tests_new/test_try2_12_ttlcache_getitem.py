import pytest
from cachetools import TTLCache

class Timer:

    def __init__(self, start=0):
        self._start = start
        self._value = start

    def __call__(self):
        return self._value

    def advance(self, delta):
        self._value += delta

def test_multiple_items_different_ttls():
    """Test that items with different TTLs expire independently."""
    timer = Timer(0)
    cache = TTLCache(maxsize=10, ttl=5, timer=timer)
    cache[1] = 100
    cache[2] = 200
    cache[3] = 300
    timer.advance(3)
    assert cache[1] == 100
    assert cache[2] == 200
    assert cache[3] == 300
    timer.advance(5)
    with pytest.raises(KeyError):
        cache[1]
    with pytest.raises(KeyError):
        cache[2]
    with pytest.raises(KeyError):
        cache[3]

def test_rapid_add_and_access():
    """Test rapid sequence of adds and accesses within TTL."""
    timer = Timer(0)
    cache = TTLCache(maxsize=5, ttl=10, timer=timer)
    cache[1] = 100
    assert cache[1] == 100
    cache[2] = 200
    assert cache[2] == 200
    cache[3] = 300
    assert cache[3] == 300
    timer.advance(5)
    assert cache[1] == 100
    assert cache[2] == 200
    assert cache[3] == 300

def test_zero_ttl_items_expire_immediately():
    """Test that items with zero TTL expire immediately."""
    timer = Timer(0)
    cache = TTLCache(maxsize=5, ttl=0, timer=timer)
    cache[1] = 100
    assert cache[1] == 100
    timer.advance(1)
    with pytest.raises(KeyError):
        cache[1]

def test_negative_ttl_items():
    """Test behavior with negative TTL (should expire immediately)."""
    timer = Timer(0)
    cache = TTLCache(maxsize=5, ttl=-1, timer=timer)
    cache[1] = 100
    with pytest.raises(KeyError):
        cache[1]

def test_many_operations_same_key():
    """Test multiple accesses to the same key over time."""
    timer = Timer(0)
    cache = TTLCache(maxsize=5, ttl=10, timer=timer)
    cache[1] = 100
    assert cache[1] == 100
    assert cache[1] == 100
    assert cache[1] == 100
    timer.advance(15)
    with pytest.raises(KeyError):
        cache[1]
    assert len(cache) == 0

def test_cache_with_small_maxsize():
    """Test TTL cache with very small maxsize."""
    timer = Timer(0)
    cache = TTLCache(maxsize=1, ttl=5, timer=timer)
    cache[1] = 100
    timer.advance(10)
    with pytest.raises(KeyError):
        cache[1]
    assert len(cache) == 0

def test_accessing_nonexistent_key_twice():
    """Test accessing a nonexistent key multiple times."""
    timer = Timer(0)
    cache = TTLCache(maxsize=5, ttl=10, timer=timer)
    with pytest.raises(KeyError):
        cache[1]
    with pytest.raises(KeyError):
        cache[1]
    assert len(cache) == 0

def test_timer_advancement_between_accesses():
    """Test that timer advancement between accesses affects expiry."""
    timer = Timer(0)
    cache = TTLCache(maxsize=5, ttl=5, timer=timer)
    cache[1] = 100
    assert cache[1] == 100
    timer.advance(3)
    assert cache[1] == 100
    timer.advance(4)
    with pytest.raises(KeyError):
        cache[1]
