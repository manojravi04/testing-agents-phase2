import pytest
from cachetools import TTLCache


class MockTimer:
    """A mock timer that returns a controllable time value."""
    def __init__(self, start_time=0):
        self.current_time = start_time
    
    def __call__(self):
        return self.current_time


class TestTTLCacheDelitem:
    """Tests for TTLCache.__delitem__ focusing on expiry behavior."""
    
    def test_delitem_existing_key_before_expiry(self):
        """Test deleting an existing key before it expires."""
        # Setup: cache with 100 second TTL, current time 0
        # Add key at time 0, expires at time 100
        # Delete at time 0 (well before expiry)
        # Expected: deletion succeeds, key removed
        cache = TTLCache(maxsize=10, ttl=100, timer=MockTimer(0))
        cache['key'] = 'value'
        del cache['key']
        assert 'key' not in cache
    
    def test_delitem_expired_key_raises_keyerror(self):
        """Test that deleting an expired key raises KeyError."""
        # Setup: cache with 10 second TTL, current time 0
        # Add key at time 0, expires at time 10
        # Advance time to 100 (well past expiry)
        # Expected: deletion fails with KeyError
        cache = TTLCache(maxsize=10, ttl=10, timer=MockTimer(0))
        cache['key'] = 'value'
        MockTimer(100)  # Advance time past expiry
        with pytest.raises(KeyError):
            del cache['key']
    
    def test_delitem_at_expiry_boundary_succeeds(self):
        """Test deleting a key exactly at expiry time succeeds."""
        # Setup: cache with 10 second TTL, current time 0
        # Add key at time 0, expires at time 10
        # At exactly expiry time (timer() == expires), timer() <= expires is True
        # Expected: deletion succeeds
        cache = TTLCache(maxsize=10, ttl=10, timer=MockTimer(0))
        cache['key'] = 'value'
        MockTimer(10)  # Time is exactly at expiry
        del cache['key']
        assert 'key' not in cache
    
    def test_delitem_just_after_expiry_fails(self):
        """Test deleting a key just after expiry time fails."""
        # Setup: cache with 10 second TTL, current time 0
        # Add key at time 0, expires at time 10
        # At time 11 (just past expiry), timer() <= expires is False
        # Expected: deletion fails with KeyError
        cache = TTLCache(maxsize=10, ttl=10, timer=MockTimer(0))
        cache['key'] = 'value'
        MockTimer(10)  # At expiry
        MockTimer(11)  # Just past expiry
        with pytest.raises(KeyError):
            del cache['key']
    
    def test_delitem_nonexistent_key(self):
        """Test deleting a key that was never added."""
        # Setup: empty cache
        # Expected: deletion of nonexistent key raises KeyError
        cache = TTLCache(maxsize=10, ttl=100, timer=MockTimer(0))
        with pytest.raises(KeyError):
            del cache['nonexistent']
    
    def test_delitem_multiple_keys(self):
        """Test deleting multiple keys in sequence."""
        # Setup: cache with 100 second TTL
        # Add two keys, delete one, verify other still exists
        # Delete second key
        # Expected: first deletion succeeds, second deletion succeeds
        cache = TTLCache(maxsize=10, ttl=100, timer=MockTimer(0))
        cache['key1'] = 'value1'
        cache['key2'] = 'value2'
        del cache['key1']
        assert 'key1' not in cache
        assert 'key2' in cache
        del cache['key2']
        assert 'key2' not in cache
    
    def test_delitem_with_different_ttl_values(self):
        """Test deleting keys with various TTL values."""
        # Setup: cache with 5 second TTL
        # Add key at time 0, expires at time 5
        # Delete at time 3 (before expiry)
        # Expected: deletion succeeds
        cache = TTLCache(maxsize=10, ttl=5, timer=MockTimer(0))
        cache['key'] = 'value'
        MockTimer(3)  # Still within TTL
        del cache['key']
        assert 'key' not in cache
    
    def test_delitem_with_long_ttl(self):
        """Test deleting a key with a very long TTL."""
        # Setup: cache with 1000 second TTL
        # Add key at time 0, expires at time 1000
        # Delete at time 50 (well within TTL)
        # Expected: deletion succeeds
        cache = TTLCache(maxsize=10, ttl=1000, timer=MockTimer(0))
        cache['key'] = 'value'
        MockTimer(50)  # Still well within TTL
        del cache['key']
        assert 'key' not in cache