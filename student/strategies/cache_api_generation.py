"""Conservative public-contract tests for cachetools decorators and timed caches.

Only activates when analyzed modules expose the expected API surface. Never
uses development bug IDs or evaluation outcomes.
"""


def generate_cache_api_candidates(plan, make_candidate):
    if not isinstance(plan, list):
        return []

    found = {
        (item.get("module"), item.get("function"), item.get("class_name"))
        for item in plan if isinstance(item, dict)
    }

    decorator_names = {
        "fifo_cache", "lfu_cache", "lru_cache", "mru_cache",
        "rr_cache", "ttl_cache",
    }
    has_decorators = all(
        ("cachetools.func", name, None) in found
        for name in decorator_names
    )
    has_cached = any(
        module == "cachetools" and name == "cached"
        for module, name, cls in found
        if cls is None
    )
    has_timed = all(
        any(module.startswith("cachetools") and cls == cname
            and name == method
            for module, name, cls in found if isinstance(module, str))
        for cname in ("TTLCache", "TLRUCache")
        for method in ("__init__", "__setitem__", "__delitem__", "expire")
    )

    # Match a known public API; do not infer these semantics from a name alone.
    if not (has_decorators and has_cached and has_timed):
        return []

    source = '''import pytest
from cachetools import LRUCache, TTLCache, TLRUCache, cached
from cachetools.func import (
    fifo_cache, lfu_cache, lru_cache, mru_cache, rr_cache, ttl_cache,
)


class FakeClock:
    def __init__(self):
        self.now = 0

    def __call__(self):
        return self.now


@pytest.mark.parametrize(
    "decorator",
    [fifo_cache, lfu_cache, lru_cache, mru_cache, rr_cache],
)
def test_cache_function_default_capacity(decorator):
    @decorator
    def square(value):
        return value * value

    assert square.cache_parameters()["maxsize"] == 128


def test_ttl_function_default_capacity():
    @ttl_cache(ttl=100)
    def square(value):
        return value * value

    assert square.cache_parameters()["maxsize"] == 128


def test_cached_statistics_and_clear():
    calls = []

    @cached(cache=LRUCache(maxsize=4), info=True)
    def compute(value):
        calls.append(value)
        return value * 10

    assert compute(2) == 20
    assert compute(2) == 20
    assert compute(3) == 30
    assert calls == [2, 3]

    info = compute.cache_info()
    assert info.hits == 1
    assert info.misses == 2
    assert info.currsize == 2

    compute.cache_clear()

    info = compute.cache_info()
    assert info.hits == 0
    assert info.misses == 0
    assert info.currsize == 0

    assert compute(2) == 20
    assert calls == [2, 3, 2]


def test_ttl_deletion_expiration_boundary():
    clock = FakeClock()
    cache = TTLCache(maxsize=3, ttl=5, timer=clock)

    cache["key"] = "value"
    clock.now = 4
    assert cache["key"] == "value"
    del cache["key"]
    assert "key" not in cache

    cache["key"] = "new"
    clock.now = 9
    assert "key" not in cache
    with pytest.raises(KeyError):
        del cache["key"]


def test_tlru_deletion_expiration_boundary():
    clock = FakeClock()
    cache = TLRUCache(
        maxsize=3,
        ttu=lambda key, value, now: now + 5,
        timer=clock,
    )

    cache["key"] = "value"
    clock.now = 4
    assert cache["key"] == "value"
    del cache["key"]
    assert "key" not in cache

    cache["key"] = "new"
    clock.now = 9
    assert "key" not in cache
    with pytest.raises(KeyError):
        del cache["key"]


def test_tlru_expire_with_explicit_time():
    clock = FakeClock()
    cache = TLRUCache(
        maxsize=3,
        ttu=lambda key, value, now: now + value,
        timer=clock,
    )

    cache["short"] = 2
    cache["long"] = 8
    cache.expire(time=2)
    assert "short" not in cache
    assert cache["long"] == 8

    cache.expire(time=8)
    assert "long" not in cache
'''
    return [make_candidate("cachetools", "public_decorator_and_expiry_contracts", source)]
