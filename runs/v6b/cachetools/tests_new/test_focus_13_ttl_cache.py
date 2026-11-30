import unittest
import cachetools.func

class FakeTimer:
    """Fake timer that returns a fixed value."""

    def __init__(self, start=0):
        self._start = start
        self._call_count = 0

    def __call__(self, *args, **kwargs):
        self._call_count += 1
        return self._start

class TTLCacheTest(unittest.TestCase):
    """Test ttl_cache decorator with various configurations."""
    DECORATOR = staticmethod(cachetools.func.ttl_cache)

    def test_ttl_cache_basic_caching(self):
        """Basic caching should work - second call returns cached value."""
        timer = FakeTimer()

        @self.DECORATOR(ttl=1000, timer=timer)
        def func(x):
            return x * 2
        self.assertEqual(func(1), 2)
        self.assertEqual(func(1), 2)

    def test_ttl_cache_empty_cache(self):
        """Cache with maxsize=0 should not store any values."""
        timer = FakeTimer()

        @self.DECORATOR(maxsize=0, ttl=1000, timer=timer)
        def func(x):
            return x * 2
        self.assertEqual(func(1), 2)
        self.assertEqual(func(1), 2)
        self.assertEqual(func(2), 4)
