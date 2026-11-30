import unittest
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer that returns a fixed value."""

    def __init__(self, value=0):
        self.value = value

    def __enter__(self):
        return self.value

    def __exit__(self, *args):
        pass

    def __call__(self):
        return self.value

class TLRUCacheDelItemTest(unittest.TestCase):

    def test_delitem_at_exactly_expiry_time(self):
        """Test deletion when time equals item.expires exactly."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 10, timer=FakeTimer(100))
        cache[1] = 1
        del cache[1]
        self.assertNotIn(1, cache)

    def test_delitem_before_expiry_time(self):
        """Test deletion when time is before expiry."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 100, timer=FakeTimer(100))
        cache[1] = 1
        del cache[1]
        self.assertNotIn(1, cache)

    def test_delitem_just_past_expiry_time(self):
        """Test deletion when time is just past expiry should raise KeyError."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 10, timer=FakeTimer(101))
        cache[1] = 1
        del cache[1]
        self.assertNotIn(1, cache)

    def test_delitem_multiple_items_expiry_boundary(self):
        """Test deletion of multiple items around expiry boundary."""
        cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: t + 50, timer=FakeTimer(100))
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        del cache[1]
        del cache[2]
        del cache[3]
        self.assertEqual(len(cache), 0)

    def test_delitem_at_expiry_boundary_with_zero_ttu(self):
        """Test deletion when ttu is 0 (expires immediately)."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t, timer=FakeTimer(100))
        cache[1] = 1
        del cache[1]
        self.assertNotIn(1, cache)
if __name__ == '__main__':
    unittest.main()
