import unittest
from cachetools import TTLCache


class Timer:
    def __init__(self, auto=False):
        self.auto = auto
        self.time = 0

    def __call__(self):
        if self.auto:
            self.time += 1
        return self.time

    def tick(self):
        self.time += 1


class TestTTLCache(unittest.TestCase):
    def test_contains_exactly_at_expiration(self):
        """Items should be accessible when timer equals expires (<= comparison).
        [docs/index.rst:115-156]"""
        cache = TTLCache(maxsize=2, ttl=10, timer=Timer())
        cache[1] = 1
        cache.timer.tick()  # timer = 1
        cache.timer.tick()  # timer = 2
        cache.timer.tick()  # timer = 3
        cache.timer.tick()  # timer = 4
        cache.timer.tick()  # timer = 5
        cache.timer.tick()  # timer = 6
        cache.timer.tick()  # timer = 7
        cache.timer.tick()  # timer = 8
        cache.timer.tick()  # timer = 9
        cache.timer.tick()  # timer = 10, expires = 10
        # At exactly expires, item should still be in cache (<= comparison)
        self.assertIn(1, cache)

























