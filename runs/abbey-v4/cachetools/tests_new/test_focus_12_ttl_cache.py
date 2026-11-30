import unittest
import cachetools.func

class FakeTimer:
    """Fake timer for testing TTL behavior."""

    def __init__(self, start=0):
        self._time = start

    def __call__(self):
        return self._time

    def advance(self, seconds):
        self._time += seconds

class TTLCacheTest(unittest.TestCase):

    def test_maxsize_none_unbounded(self):
        """Test that maxsize=None creates an unbounded cache that doesn't evict."""
        fake_timer = FakeTimer()

        @cachetools.func.ttl_cache(maxsize=None, ttl=10, timer=fake_timer)
        def my_func(key):
            return f'value_{key}'
        for i in range(50):
            my_func(f'key{i}')
        self.assertEqual(my_func('key0'), 'value_key0')
        self.assertEqual(my_func('key49'), 'value_key49')

    def test_ttl_expiration(self):
        """Test that values expire after ttl time has passed."""
        fake_timer = FakeTimer()

        @cachetools.func.ttl_cache(ttl=5, timer=fake_timer)
        def my_func(key):
            return f'value_{key}'
        my_func('key1')
        self.assertEqual(my_func('key1'), 'value_key1')
        fake_timer.advance(10)
        with self.assertRaises(KeyError):
            my_func('key1')

    def test_ttl_not_expired_within_limit(self):
        """Test that values remain valid within ttl time."""
        fake_timer = FakeTimer()

        @cachetools.func.ttl_cache(ttl=100, timer=fake_timer)
        def my_func(key):
            return f'value_{key}'
        my_func('key1')
        fake_timer.advance(50)
        self.assertEqual(my_func('key1'), 'value_key1')

    def test_lru_eviction_with_ttl(self):
        """Test LRU eviction when cache reaches maxsize."""
        fake_timer = FakeTimer()

        @cachetools.func.ttl_cache(maxsize=2, ttl=100, timer=fake_timer)
        def my_func(key):
            return f'value_{key}'
        my_func('key1')
        my_func('key2')
        self.assertEqual(my_func('key1'), 'value_key1')
        self.assertEqual(my_func('key2'), 'value_key2')
        my_func('key3')
        with self.assertRaises(KeyError):
            my_func('key1')
        self.assertEqual(my_func('key2'), 'value_key2')
        self.assertEqual(my_func('key3'), 'value_key3')

    def test_ttl_and_lru_interaction(self):
        """Test that TTL expiration doesn't prevent LRU eviction."""
        fake_timer = FakeTimer()

        @cachetools.func.ttl_cache(maxsize=2, ttl=5, timer=fake_timer)
        def my_func(key):
            return f'value_{key}'
        my_func('key1')
        my_func('key2')
        my_func('key3')
        fake_timer.advance(10)
        with self.assertRaises(KeyError):
            my_func('key2')
        self.assertEqual(my_func('key3'), 'value_key3')

    def test_maxsize_one(self):
        """Test that maxsize=1 keeps only the most recent item."""
        fake_timer = FakeTimer()

        @cachetools.func.ttl_cache(maxsize=1, ttl=100, timer=fake_timer)
        def my_func(key):
            return f'value_{key}'
        my_func('key1')
        self.assertEqual(my_func('key1'), 'value_key1')
        my_func('key2')
        with self.assertRaises(KeyError):
            my_func('key1')
        self.assertEqual(my_func('key2'), 'value_key2')
