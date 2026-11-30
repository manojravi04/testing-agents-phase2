import pytest
import cachetools


def test_lru_cache_default_size_one():
    """Test LRU cache with default size returns 1 for __getitem__."""
    cache = cachetools.LRUCache(maxsize=1)
    cache['key'] = 'value'
    assert cache['key'] == 'value'


def test_lru_cache_size_zero():
    """Test LRU cache with size 0 (edge case boundary)."""
    cache = cachetools.LRUCache(maxsize=0)
    assert cache.get('key') is None


def test_lru_cache_size_one():
    """Test LRU cache with size 1 (boundary value)."""
    cache = cachetools.LRUCache(maxsize=1)
    cache['key'] = 'value'
    assert cache['key'] == 'value'


def test_lru_cache_size_two():
    """Test LRU cache with size 2 (just past boundary)."""
    cache = cachetools.LRUCache(maxsize=2)
    cache['key1'] = 'value1'
    cache['key2'] = 'value2'
    assert cache['key1'] == 'value1'
    assert cache['key2'] == 'value2'


def test_fifo_cache_default_size_one():
    """Test FIFO cache with default size returns 1 for __getitem__."""
    cache = cachetools.FIFOCache(maxsize=1)
    cache['key'] = 'value'
    assert cache['key'] == 'value'


def test_fifo_cache_size_zero():
    """Test FIFO cache with size 0 (edge case boundary)."""
    cache = cachetools.FIFOCache(maxsize=0)
    assert cache.get('key') is None


def test_fifo_cache_size_one():
    """Test FIFO cache with size 1 (boundary value)."""
    cache = cachetools.FIFOCache(maxsize=1)
    cache['key'] = 'value'
    assert cache['key'] == 'value'


def test_fifo_cache_size_two():
    """Test FIFO cache with size 2 (just past boundary)."""
    cache = cachetools.FIFOCache(maxsize=2)
    cache['key1'] = 'value1'
    cache['key2'] = 'value2'
    assert cache['key1'] == 'value1'
    assert cache['key2'] == 'value2'


def test_mru_cache_default_size_one():
    """Test MRU cache with default size returns 1 for __getitem__."""
    cache = cachetools.MRUCache(maxsize=1)
    cache['key'] = 'value'
    assert cache['key'] == 'value'


def test_mru_cache_size_zero():
    """Test MRU cache with size 0 (edge case boundary)."""
    cache = cachetools.MRUCache(maxsize=0)
    assert cache.get('key') is None


def test_mru_cache_size_one():
    """Test MRU cache with size 1 (boundary value)."""
    cache = cachetools.MRUCache(maxsize=1)
    cache['key'] = 'value'
    assert cache['key'] == 'value'


def test_mru_cache_size_two():
    """Test MRU cache with size 2 (just past boundary)."""
    cache = cachetools.MRUCache(maxsize=2)
    cache['key1'] = 'value1'
    cache['key2'] = 'value2'
    assert cache['key1'] == 'value1'
    assert cache['key2'] == 'value2'


def test_ttl_cache_default_size_one():
    """Test TTL cache with default size returns 1 for __getitem__."""
    cache = cachetools.TTLCache(maxsize=1, ttl=10)
    cache['key'] = 'value'
    assert cache['key'] == 'value'


def test_ttl_cache_size_zero():
    """Test TTL cache with size 0 (edge case boundary)."""
    cache = cachetools.TTLCache(maxsize=0, ttl=10)
    assert cache.get('key') is None


def test_ttl_cache_size_one():
    """Test TTL cache with size 1 (boundary value)."""
    cache = cachetools.TTLCache(maxsize=1, ttl=10)
    cache['key'] = 'value'
    assert cache['key'] == 'value'


def test_ttl_cache_size_two():
    """Test TTL cache with size 2 (just past boundary)."""
    cache = cachetools.TTLCache(maxsize=2, ttl=10)
    cache['key1'] = 'value1'
    cache['key2'] = 'value2'
    assert cache['key1'] == 'value1'
    assert cache['key2'] == 'value2'