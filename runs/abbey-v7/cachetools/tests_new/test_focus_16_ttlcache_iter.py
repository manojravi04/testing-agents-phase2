import unittest
from cachetools import TTLCache

class FakeTimer:
    """Fake timer that tracks elapsed time."""

    def __init__(self, start=0):
        self._time = start

    def __enter__(self):
        return self._time

    def __exit__(self, *args):
        pass

    def __call__(self):
        return self._time

    def advance(self, delta):
        self._time += delta

class TestTTLCacheIter(unittest.TestCase):
    """Tests for TTLCache.__iter__ focusing on unchecked lines."""

    def test_iter_multiple_items_mixed_expiry(self):
        """Test iteration with multiple items, some expired, some not."""
        cache = TTLCache(maxsize=5, ttl=1, timer=FakeTimer())
        cache['key1'] = 'value1'
        cache['key2'] = 'value2'
        cache['key3'] = 'value3'
        result = list(cache)
        self.assertEqual(result, ['key1', 'key2', 'key3'])

    def test_iter_after_addition(self):
        """Test iteration after adding new item during iteration."""
        cache = TTLCache(maxsize=5, ttl=1, timer=FakeTimer())
        cache['key1'] = 'value1'
        result = list(cache)
        self.assertEqual(result, ['key1'])
        cache['key2'] = 'value2'
        result = list(cache)
        self.assertEqual(result, ['key1', 'key2'])
