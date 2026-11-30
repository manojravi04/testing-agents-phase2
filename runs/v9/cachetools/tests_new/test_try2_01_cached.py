import pytest
import cachetools
from cachetools import cached, LRUCache
import threading

def test_cache_with_proper_lock():
    """Test cached decorator with proper threading.Lock.
    
    When lock is provided, the decorator should use it for thread-safe operations.
    This tests the lock parameter with a proper context manager.
    """
    cache = LRUCache(maxsize=10)
    lock = threading.Lock()
    call_count = []

    @cached(cache=cache, lock=lock, info=True)
    def func(x):
        call_count.append(x)
        return x * 2
    func(1)
    func(1)
    func(2)
    assert len(call_count) == 2, f'Expected 2 calls, got {len(call_count)}'
    assert call_count == [1, 2], f'Expected [1, 2], got {call_count}'

def test_cache_clear_with_proper_lock():
    """Test cache_clear() with proper threading.Lock.
    
    When lock is provided, cache_clear() should use the lock.
    """
    cache = LRUCache(maxsize=10)
    lock = threading.Lock()

    @cached(cache=cache, lock=lock, info=True)
    def func(x):
        return x * 2
    func(1)
    func(2)
    func(3)
    assert len(cache) == 3, f'Expected 3 entries, got {len(cache)}'
    func.cache_clear()
    assert len(cache) == 0, f'Expected 0 entries after clear, got {len(cache)}'
