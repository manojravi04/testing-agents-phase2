import pytest
import cachetools
import cachetools.keys

def test_wrapper_caches_existing_key():
    """Test that wrapper returns cached value when key exists."""
    cache = {}
    call_count = [0]

    @cachetools.cached(cache=cache)
    def func(x):
        call_count[0] += 1
        return x * 2
    assert func(5) == 10
    assert call_count[0] == 1
    assert cachetools.keys.hashkey(5) in cache
    assert func(5) == 10
    assert call_count[0] == 1

def test_wrapper_calls_func_on_missing_key():
    """Test that wrapper calls func when key is not in cache."""
    cache = {}
    call_count = [0]

    @cachetools.cached(cache=cache)
    def func(x):
        call_count[0] += 1
        return x * 2
    assert func(3) == 6
    assert call_count[0] == 1
    assert cachetools.keys.hashkey(3) in cache
    assert func(3) == 6
    assert call_count[0] == 1

def test_wrapper_with_multiple_different_keys():
    """Test that wrapper handles multiple different keys correctly."""
    cache = {}
    call_count = [0]

    @cachetools.cached(cache=cache)
    def func(x):
        call_count[0] += 1
        return x * 2
    assert func(1) == 2
    assert call_count[0] == 1
    assert len(cache) == 1
    assert func(2) == 4
    assert call_count[0] == 2
    assert len(cache) == 2
    assert func(3) == 6
    assert call_count[0] == 3
    assert len(cache) == 3
    assert func(1) == 2
    assert call_count[0] == 3

def test_wrapper_with_empty_cache():
    """Test that wrapper works with empty cache."""
    cache = {}
    call_count = [0]

    @cachetools.cached(cache=cache)
    def func(x):
        call_count[0] += 1
        return x
    assert len(cache) == 0
    assert call_count[0] == 0
    assert func(42) == 42
    assert len(cache) == 1
    assert call_count[0] == 1

def test_wrapper_with_dict_cache():
    """Test that wrapper works with plain dict as cache."""
    cache = {}
    call_count = [0]

    @cachetools.cached(cache=cache)
    def func(x):
        call_count[0] += 1
        return x * 2
    assert func(10) == 20
    assert call_count[0] == 1
    assert len(cache) == 1
    assert func(10) == 20
    assert call_count[0] == 1

def test_wrapper_with_custom_key():
    """Test that wrapper uses custom key function."""
    cache = {}
    call_count = [0]

    @cachetools.cached(cache=cache, key=cachetools.keys.hashkey)
    def func(x):
        call_count[0] += 1
        return x
    assert func(1) == 1
    assert call_count[0] == 1
    assert cachetools.keys.hashkey(1) in cache
    assert func(1.0) == 1
    assert call_count[0] == 1

def test_wrapper_preserves_cache_state():
    """Test that wrapper preserves cache state after multiple operations."""
    cache = {}
    call_count = [0]

    @cachetools.cached(cache=cache)
    def func(x):
        call_count[0] += 1
        return x
    func(1)
    func(2)
    func(3)
    assert len(cache) == 3
    assert call_count[0] == 3
    func(1)
    func(2)
    assert len(cache) == 3
    assert call_count[0] == 3
    func(4)
    assert len(cache) == 4
    assert call_count[0] == 4
