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

    def test_lru_behavior_with_ttl(self):
        """Test that LRU eviction works with TTL.
        
        Combines LRU eviction with time-based expiration.
        """
        cache = TLRUCache(maxsize=2, ttu=FakeTTU(3600), timer=FakeTimer())
        cache[1] = 'val1'
        cache[2] = 'val2'
        self.assertEqual('val1', cache[1])
        self.assertEqual('val2', cache[2])
        cache[3] = 'val3'
        self.assertEqual('val3', cache[3])
        self.assertEqual(2, len(cache))
        with self.assertRaises(KeyError):
            cache[1]
        self.assertEqual('val2', cache[2])
        self.assertEqual('val3', cache[3])
if __name__ == '__main__':
    unittest.main()
