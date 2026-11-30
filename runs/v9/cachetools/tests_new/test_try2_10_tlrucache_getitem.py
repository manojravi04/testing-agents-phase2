import math
import pytest
from cachetools import TLRUCache


class Timer:
    """Fake timer for testing."""
    def __init__(self, start=0):
        self._time = start

    def __call__(self):
        return self._time

    def advance(self, delta):
        self._time += delta


class TLRUTestCache(TLRUCache):
    """TLRUCache with infinite TTL for simple testing."""
    def default_ttu(self, _key, _value, _time):
        return math.inf

    def __init__(self, maxsize, ttu=default_ttu, **kwargs):
        TLRUCache.__init__(self, maxsize, ttu, timer=Timer(), **kwargs)


class TLRUCacheGetItemTest:
    """Tests for TLRUCache.__getitem__ focusing on edge cases and documented behavior."""

    def test_multiple_keys_one_expired(self):
        """Test accessing multiple keys where some are expired and some are not."""
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 10, timer=Timer())
        cache[1] = "value1"
        cache[2] = "value2"
        cache[3] = "value3"
        self.assertEqual(0, cache.timer())
        
        # All should work initially
        self.assertEqual("value1", cache[1])
        self.assertEqual("value2", cache[2])
        self.assertEqual("value3", cache[3])
        
        # Advance time to expire key 1 and 2 but not 3
        cache.timer().advance(5)  # timer=5, expires=10
        self.assertEqual("value1", cache[1])  # not expired
        self.assertEqual("value2", cache[2])  # not expired
        self.assertEqual("value3", cache[3])  # not expired
        
        # Advance to expire 1 and 2
        cache.timer().advance(5)  # timer=10, expires=10
        with pytest.raises(KeyError):
            cache[1]  # expired
        with pytest.raises(KeyError):
            cache[2]  # expired
        self.assertEqual("value3", cache[3])  # still valid

    def test_empty_cache_getitem(self):
        """Test accessing a key in an empty cache."""
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 10, timer=Timer())
        with pytest.raises(KeyError):
            cache[1]
        # Cache should remain empty
        self.assertEqual(0, len(cache))

    def test_cache_with_zero_maxsize(self):
        """Test cache with maxsize=0 cannot store any items."""
        cache = TLRUCache(maxsize=0, ttu=lambda k, v, t: t + 10, timer=Timer())
        with pytest.raises(KeyError):
            cache[1]
        with pytest.raises(KeyError):
            cache[2]
        # Cache should remain empty
        self.assertEqual(0, len(cache))

    def test_cache_with_one_maxsize(self):
        """Test cache with maxsize=1 stores only one item."""
        cache = TLRUCache(maxsize=1, ttu=lambda k, v, t: t + 10, timer=Timer())
        cache[1] = "value1"
        self.assertEqual("value1", cache[1])
        
        # Add another item, should evict first
        cache[2] = "value2"
        self.assertEqual("value2", cache[2])
        with pytest.raises(KeyError):
            cache[1]  # should be evicted

    def test_multiple_items_same_expiration(self):
        """Test multiple items with same expiration time."""
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 5, timer=Timer())
        cache[1] = "v1"
        cache[2] = "v2"
        cache[3] = "v3"
        
        # All valid initially
        self.assertEqual("v1", cache[1])
        self.assertEqual("v2", cache[2])
        self.assertEqual("v3", cache[3])
        
        # Advance to expire all
        cache.timer().advance(5)  # timer=5, expires=5
        with pytest.raises(KeyError):
            cache[1]
        with pytest.raises(KeyError):
            cache[2]
        with pytest.raises(KeyError):
            cache[3]

    def test_item_access_does_not_affect_expiration(self):
        """Test that accessing an item doesn't change its expiration time."""
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 5, timer=Timer())
        cache[1] = "value"
        self.assertEqual(0, cache.timer())
        
        # Access the item multiple times
        cache[1]
        cache[1]
        cache[1]
        
        # Should still expire at the same time
        cache.timer().advance(5)  # timer=5, expires=5
        self.assertEqual("value", cache[1])  # not expired
        cache.timer().advance(1)  # timer=6, expires=5
        with pytest.raises(KeyError):
            cache[1]  # expired

    def test_many_items_access_pattern(self):
        """Test accessing items in a pattern with various expiration states."""
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 8, timer=Timer())
        for i in range(1, 11):
            cache[i] = f"value{i}"
        
        # All valid initially
        for i in range(1, 11):
            self.assertEqual(f"value{i}", cache[i])
        
        # Advance to expire first half
        cache.timer().advance(4)  # timer=4, expires=8
        for i in range(1, 11):
            self.assertEqual(f"value{i}", cache[i])  # all still valid
        
        # Advance to expire all
        cache.timer().advance(4)  # timer=8, expires=8
        for i in range(1, 11):
            with pytest.raises(KeyError):
                cache[i]  # all expired

    def test_timer_at_expiration_boundary(self):
        """Test exact behavior at expiration boundary."""
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 7, timer=Timer())
        cache[1] = "value"
        
        # timer=0, expires=7: valid
        self.assertEqual("value", cache[1])
        
        # timer=7, expires=7: should still be valid (timer <= expires)
        cache.timer().advance(7)
        self.assertEqual("value", cache[1])
        
        # timer=8, expires=7: should be expired
        cache.timer().advance(1)
        with pytest.raises(KeyError):
            cache[1]

    def test_cache_with_large_maxsize(self):
        """Test cache with large maxsize handles many items."""
        cache = TLRUCache(maxsize=100, ttu=lambda k, v, t: t + 10, timer=Timer())
        for i in range(1, 101):
            cache[i] = f"value{i}"
        
        # All should be accessible
        for i in range(1, 101):
            self.assertEqual(f"value{i}", cache[i])
        
        # Advance to expire all
        cache.timer().advance(10)
        for i in range(1, 101):
            with pytest.raises(KeyError):
                cache[i]

    def test_timer_reset_after_expiration(self):
        """Test that timer can be reset and items can be added again."""
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 5, timer=Timer())
        cache[1] = "value"
        
        # Expire the item
        cache.timer().advance(5)
        with pytest.raises(KeyError):
            cache[1]
        
        # Add new item
        cache[2] = "new_value"
        self.assertEqual("new_value", cache[2])
        
        # Advance to expire new item
        cache.timer().advance(5)
        with pytest.raises(KeyError):
            cache[2]
        
        # Timer should continue from where it was
        self.assertEqual(10, cache.timer())