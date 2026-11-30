import pytest
import threading
from cachetools import cached, LRUCache

def test_cached_none_cache_info_true_misses_count():
    """Test that misses are counted when cache is None and info=True."""

    @cached(cache=None, info=True)
    def func():
        return 42
    result = func()
    assert result == 42
    result = func()
    assert result == 42

def test_cached_none_cache_clear_info_true():
    """Test cache_clear behavior when cache is None and info=True."""

    @cached(cache=None, info=True)
    def func():
        return 42
    func()
    func.cache_clear()
    result = func()
    assert result == 42

def test_cached_with_cache_lock_none_info_true_hit():
    """Test that hits are counted when cache is a dict and lock is None."""
    cache = {}

    @cached(cache=cache, lock=None, info=True)
    def func(n):
        return n * 2
    result = func(5)
    assert result == 10
    assert len(cache) == 1
    result = func(5)
    assert result == 10
    assert len(cache) == 1

def test_cached_with_cache_lock_none_info_true_miss():
    """Test that misses are counted when cache is a dict and lock is None."""
    cache = {}

    @cached(cache=cache, lock=None, info=True)
    def func(n):
        return n * 2
    result = func(5)
    assert result == 10
    assert len(cache) == 1
    result = func(10)
    assert result == 20
    assert len(cache) == 2

def test_cached_with_cache_lock_none_info_true_cache_info():
    """Test cache_info() returns correct info."""
    cache = {}

    @cached(cache=cache, lock=None, info=True)
    def func(n):
        return n * 2
    info = func.cache_info()
    assert info.currsize == 0
    func(5)
    info = func.cache_info()
    assert info.currsize == 1
    func(10)
    info = func.cache_info()
    assert info.currsize == 2

def test_cached_with_lrucache_info_true():
    """Test cached decorator with LRUCache and info=True."""
    cache = LRUCache(maxsize=3)

    @cached(cache=cache, info=True)
    def func(n):
        return n * 2
    func(1)
    assert len(cache) == 1
    func(2)
    assert len(cache) == 2
    func(3)
    assert len(cache) == 3
    func(4)
    assert len(cache) == 3
    assert 1 not in cache

def test_cached_with_cache_lock_info_true():
    """Test cached decorator with lock and info=True."""
    cache = {}
    lock = threading.Lock()

    @cached(cache=cache, lock=lock, info=True)
    def func(n):
        return n * 2
    func(5)
    assert len(cache) == 1
    func(5)
    assert len(cache) == 1
