import unittest
from cachetools import TLRUCache

class FakeTimer:
    """A timer that can be advanced for testing."""

    def __init__(self, initial=0):
        self._time = initial

    def __call__(self):
        return self._time

    def advance(self, delta):
        self._time += delta

class FakeTTU:
    """A time-to-use function that returns a fixed duration."""

    def __init__(self, duration):
        self.duration = duration

    def __call__(self, key, value, time):
        return self.duration

class TLRUCacheGetItemTest(unittest.TestCase):

    def test_accessing_multiple_valid_items_returns_cached_values(self):
        """Test that accessing multiple valid items returns their cached values.
        
        Each access should return the cached value without modification.
        """
        cache = TLRUCache(maxsize=5, ttu=FakeTTU(100), timer=FakeTimer())
        cache[1] = 'one'
        cache[2] = 'two'
        cache[3] = 'three'
        self.assertEqual('one', cache[1])
        self.assertEqual('two', cache[2])
        self.assertEqual('three', cache[3])
        self.assertEqual(3, len(cache))

    def test_expired_item_raises_keyerror_on_access(self):
        """Test that accessing an expired item raises KeyError.
        
        When an item's expiry time has passed, accessing it should raise KeyError.
        """
        cache = TLRUCache(maxsize=5, ttu=FakeTTU(10), timer=FakeTimer())
        cache[1] = 'value1'
        cache.timer.advance(11)
        with self.assertRaises(KeyError):
            cache[1]

    def test_item_valid_when_current_time_equals_expiry_time(self):
        """Test that an item is valid when current time equals expiry time.
        
        The condition uses <= so items at exactly expiry time are still valid.
        """
        cache = TLRUCache(maxsize=5, ttu=FakeTTU(10), timer=FakeTimer())
        cache[1] = 'value1'
        cache.timer.advance(10)
        self.assertEqual('value1', cache[1])

    def test_item_invalid_when_current_time_exceeds_expiry_time(self):
        """Test that an item is invalid when current time exceeds expiry time.
        
        The condition uses <= so any time past expiry makes the item invalid.
        """
        cache = TLRUCache(maxsize=5, ttu=FakeTTU(10), timer=FakeTimer())
        cache[1] = 'value1'
        cache.timer.advance(11)
        with self.assertRaises(KeyError):
            cache[1]

    def test_missing_key_raises_keyerror_from_start(self):
        """Test that accessing a key that was never added raises KeyError.
        
        When __getitem raises KeyError initially, expired is set to False
        and __missing__ is called which raises KeyError.
        """
        cache = TLRUCache(maxsize=5, ttu=FakeTTU(100), timer=FakeTimer())
        with self.assertRaises(KeyError):
            cache[999]

    def test_multiple_expired_items_all_raise_keyerror(self):
        """Test that all expired items raise KeyError on access.
        
        Each expired item should consistently raise KeyError when accessed.
        """
        cache = TLRUCache(maxsize=3, ttu=FakeTTU(3), timer=FakeTimer())
        cache[1] = 'value1'
        cache[2] = 'value2'
        cache[3] = 'value3'
        cache.timer.advance(4)
        with self.assertRaises(KeyError):
            cache[1]
        with self.assertRaises(KeyError):
            cache[2]
        with self.assertRaises(KeyError):
            cache[3]

    def test_valid_item_access_does_not_change_cache_state(self):
        """Test that accessing valid items does not change cache state.
        
        Valid items should return their values without affecting cache structure.
        """
        cache = TLRUCache(maxsize=3, ttu=FakeTTU(100), timer=FakeTimer())
        cache[1] = 'one'
        cache[2] = 'two'
        cache[3] = 'three'
        self.assertEqual(3, len(cache))
        _ = cache[1]
        _ = cache[2]
        _ = cache[3]
        self.assertEqual(3, len(cache))
        self.assertEqual('one', cache[1])
        self.assertEqual('two', cache[2])
        self.assertEqual('three', cache[3])
