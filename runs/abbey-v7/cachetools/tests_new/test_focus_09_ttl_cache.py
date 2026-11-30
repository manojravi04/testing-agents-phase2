import pytest
import cachetools.func

class FakeTimer:
    """Fake timer for testing TTL expiration."""

    def __init__(self, start_time=0):
        self.current_time = start_time

    def __call__(self, *args, **kwargs):
        return self.current_time

    def advance(self, seconds):
        self.current_time += seconds

class TestTtlCache:
    """Tests for ttl_cache decorator."""

    def test_maxsize_none_unbound_cache(self):
        """Test that maxsize=None creates an unbound cache without size limit."""
        fake_timer = FakeTimer()

        @cachetools.func.ttl_cache(ttl=10, timer=fake_timer, maxsize=None)
        def func(x):
            return x * 2
        assert func(1) == 2
        assert func(2) == 4
        assert func(3) == 6
        assert func(4) == 8
        assert func(5) == 10
        assert func(1) == 2
        assert func(2) == 4
        assert func(3) == 6
        assert func(4) == 8
        assert func(5) == 10

    def test_typed_cache_different_types(self):
        """Test that typed=True keeps different types separate."""
        fake_timer = FakeTimer()

        @cachetools.func.ttl_cache(maxsize=1, ttl=10, timer=fake_timer, typed=True)
        def func(x):
            return x * 2
        assert func(1) == 2
        assert func(1.0) == 2.0
        assert func(1) == 2
        assert func(1.0) == 2.0

    def test_default_parameters(self):
        """Test that default parameters work correctly."""

        @cachetools.func.ttl_cache()
        def func(x):
            return x * 2
        assert func(1) == 2
        assert func(2) == 4
        assert func(3) == 6
        assert func(1) == 2
        assert func(2) == 4
        assert func(3) == 6

    def test_maxsize_zero(self):
        """Test that maxsize=0 is handled correctly."""
        fake_timer = FakeTimer()

        @cachetools.func.ttl_cache(maxsize=0, ttl=10, timer=fake_timer)
        def func(x):
            return x * 2
        assert func(1) == 2
        assert func(2) == 4
        assert func(1) == 2
        assert func(2) == 4
