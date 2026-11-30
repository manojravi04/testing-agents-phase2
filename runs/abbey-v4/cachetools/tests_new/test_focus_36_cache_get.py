import unittest
import cachetools


class TestCacheGet(unittest.TestCase):
    def test_get_existing_key(self):
        """Test that get returns value when key exists."""
        cache = cachetools.Cache(maxsize=10)
        cache['key'] = 'value'
        self.assertEqual(cache.get('key'), 'value')

    def test_get_nonexistent_key(self):
        """Test that get returns default when key doesn't exist."""
        cache = cachetools.Cache(maxsize=10)
        self.assertIsNone(cache.get('missing'))

    def test_get_nonexistent_key_with_default(self):
        """Test that get returns provided default when key doesn't exist."""
        cache = cachetools.Cache(maxsize=10)
        self.assertEqual(cache.get('missing', 'custom_default'), 'custom_default')

    def test_get_empty_cache(self):
        """Test get on completely empty cache."""
        cache = cachetools.Cache(maxsize=10)
        self.assertIsNone(cache.get('anything'))

    def test_get_with_zero_default(self):
        """Test get with 0 as default value."""
        cache = cachetools.Cache(maxsize=10)
        self.assertEqual(cache.get('missing', 0), 0)

    def test_get_with_false_default(self):
        """Test get with False as default value."""
        cache = cachetools.Cache(maxsize=10)
        self.assertEqual(cache.get('missing', False), False)

    def test_get_after_delete(self):
        """Test get returns default after key is deleted."""
        cache = cachetools.Cache(maxsize=10)
        cache['key'] = 'value'
        del cache['key']
        self.assertIsNone(cache.get('key'))

    def test_get_with_none_default(self):
        """Test get with explicit None as default."""
        cache = cachetools.Cache(maxsize=10)
        self.assertIsNone(cache.get('missing', None))