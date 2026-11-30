import pytest
from cachetools import TLRUCache


class FakeTimer:
    """Fake timer for testing."""
    def __init__(self, start=0):
        self._time = start

    def __enter__(self):
        return self._time

    def __exit__(self, *args):
        pass

    def __call__(self):
        return self._time

    def increment(self, delta):
        self._time += delta


class TLRUTestCache(TLRUCache):
    """Test cache with configurable TTL for predictable tests."""
    def default_ttu(self, _key, _value, _time):
        return 10  # Fixed TTL for predictable tests

    def __init__(self, maxsize, ttu=None, **kwargs):
        if ttu is None:
            ttu = self.default_ttu
        TLRUCache.__init__(self, maxsize, ttu, timer=FakeTimer(), **kwargs)


class TLRUCacheDelItemTest:
    """Tests for TLRUCache.__delitem__ method."""

    def test_delitem_empty_cache(self):
        """Test deleting from an empty cache raises KeyError."""
        cache = TLRUTestCache(maxsize=10)
        with pytest.raises(KeyError):
            del cache[1]

    def test_delitem_maxsize_1(self):
        """Test deletion with maxsize=1."""
        cache = TLRUTestCache(maxsize=1)
        cache[1] = 100
        del cache[1]
        assert 1 not in cache
        assert list(cache.keys()) == []

    def test_delitem_ttu_varies(self):
        """Test with different TTL values."""
        cache = TLRUTestCache(maxsize=10, ttu=lambda k, v, t: 5)
        cache[1] = 100
        cache.timer().increment(6)  # Past expiry
        with pytest.raises(KeyError):
            del cache[1]

    def test_delitem_after_setitem(self):
        """Test deletion after adding items."""
        cache = TLRUTestCache(maxsize=10)
        cache[1] = 100
        cache[2] = 200
        del cache[1]
        assert 1 not in cache
        assert 2 in cache

    def test_delitem_multiple_keys(self):
        """Test deleting multiple keys."""
        cache = TLRUTestCache(maxsize=10)
        for i in range(5):
            cache[i] = i * 10
        del cache[0]
        del cache[2]
        assert 0 not in cache
        assert 1 in cache
        assert 2 not in cache
        assert 3 in cache
        assert 4 in cache

    def test_delitem_timer_boundary(self):
        """Test deletion at exact expiry boundary."""
        cache = TLRUTestCache(maxsize=10)
        cache[1] = 100
        cache.timer().increment(10)  # Exactly at expiry
        del cache[1]
        assert 1 not in cache

    def test_delitem_timer_just_before_expiry(self):
        """Test deletion just before expiry."""
        cache = TLRUTestCache(maxsize=10)
        cache[1] = 100
        cache.timer().increment(9)  # Just before expiry
        del cache[1]
        assert 1 not in cache

    def test_delitem_timer_just_after_expiry(self):
        """Test deletion just after expiry."""
        cache = TLRUTestCache(maxsize=10)
        cache[1] = 100
        cache.timer().increment(11)  # Just after expiry
        with pytest.raises(KeyError):
            del cache[1]

    def test_delitem_after_multiple_expirations(self):
        """Test deletion after multiple items have expired."""
        cache = TLRUTestCache(maxsize=10, ttu=lambda k, v, t: 5)
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        cache.timer().increment(10)  # All items now expired
        with pytest.raises(KeyError):
            del cache[1]
        with pytest.raises(KeyError):
            del cache[2]
        with pytest.raises(KeyError):
            del cache[3]
        assert list(cache.keys()) == [1, 2, 3]

    def test_delitem_long_sequence_operations(self):
        """Test deletion after a long sequence of operations."""
        cache = TLRUTestCache(maxsize=5)
        for i in range(10):
            cache[i] = i
        del cache[0]
        del cache[5]
        del cache[9]
        remaining = list(cache.keys())
        assert len(remaining) == 7
        assert 0 not in remaining
        assert 5 not in remaining
        assert 9 not in remaining

    def test_delitem_cache_size_boundary(self):
        """Test deletion with cache at boundary size."""
        cache = TLRUTestCache(maxsize=2)
        cache[1] = 1
        cache[2] = 2
        del cache[1]
        assert list(cache.keys()) == [2]
        cache[3] = 3
        assert list(cache.keys()) == [2, 3]
        del cache[3]
        assert list(cache.keys()) == [2]