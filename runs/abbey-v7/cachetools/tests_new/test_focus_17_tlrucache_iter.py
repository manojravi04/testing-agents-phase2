import unittest
from cachetools import TLRUCache

class FakeTimer:
    """A fake timer that can be frozen at specific values."""

    def __init__(self, start_time=0):
        self._time = start_time
        self._frozen = False
        self._frozen_value = start_time

    def __enter__(self):
        self._frozen = True
        return self._frozen_value

    def __exit__(self, *args):
        self._frozen = False

    def __call__(self):
        if self._frozen:
            return self._frozen_value
        return self._time

    def reset(self, time=0):
        self._time = time
        self._frozen = False
        self._frozen_value = time

class TLRUCacheIterTest(unittest.TestCase):

    def test_iter_empty_cache(self):
        """Empty cache should yield no keys."""
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: float('inf'), timer=FakeTimer())
        result = list(cache)
        self.assertEqual(result, [])

    def test_iter_valid_items(self):
        """Cache with valid items should yield all keys."""
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: float('inf'), timer=FakeTimer())
        cache[1] = 'a'
        cache[2] = 'b'
        cache[3] = 'c'
        result = list(cache)
        self.assertEqual(result, [1, 2, 3])

    def test_iter_removed_items(self):
        """Removed items should not be yielded."""
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: float('inf'), timer=FakeTimer())
        cache[1] = 'a'
        cache[2] = 'b'
        cache[3] = 'c'
        del cache[1]
        del cache[2]
        result = list(cache)
        self.assertEqual(result, [3])

    def test_iter_after_multiple_operations(self):
        """Cache state after multiple add/remove operations."""
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: float('inf'), timer=FakeTimer())
        cache[1] = 'a'
        del cache[1]
        cache[2] = 'b'
        del cache[2]
        cache[3] = 'c'
        result = list(cache)
        self.assertEqual(result, [3])
if __name__ == '__main__':
    unittest.main()
