"""Short and long call forms must agree (written by call_forms)."""

from cachetools.func import fifo_cache, lfu_cache, lru_cache, mru_cache, rr_cache, ttl_cache


def _outcome(call, *args):
    """What a call does: its result, or the type of the exception it raises."""
    try:
        return ("returned", call(*args))
    except Exception as error:
        return ("raised", type(error).__name__)
    except SystemExit:
        return ("raised", "SystemExit")


def test_fifo_cache_short_form_same_as_long_form():
    """`fifo_cache(function)` and `fifo_cache()(function)` must behave the same (all parameters at their defaults)."""
    seen_short, seen_long = [], []

    def user_short(x):
        seen_short.append(x)
        return (x, x * 2)

    def user_long(x):
        seen_long.append(x)
        return (x, x * 2)

    short = fifo_cache(user_short)
    long = fifo_cache()(user_long)
    for i in range(131):
        assert _outcome(short, i) == _outcome(long, i)
    assert seen_short == seen_long
    for attribute in ("cache_info", "cache_parameters"):
        if hasattr(short, attribute) or hasattr(long, attribute):
            assert _outcome(getattr(short, attribute)) == _outcome(getattr(long, attribute))


def test_lfu_cache_short_form_same_as_long_form():
    """`lfu_cache(function)` and `lfu_cache()(function)` must behave the same (all parameters at their defaults)."""
    seen_short, seen_long = [], []

    def user_short(x):
        seen_short.append(x)
        return (x, x * 2)

    def user_long(x):
        seen_long.append(x)
        return (x, x * 2)

    short = lfu_cache(user_short)
    long = lfu_cache()(user_long)
    for i in range(131):
        assert _outcome(short, i) == _outcome(long, i)
    assert seen_short == seen_long
    for attribute in ("cache_info", "cache_parameters"):
        if hasattr(short, attribute) or hasattr(long, attribute):
            assert _outcome(getattr(short, attribute)) == _outcome(getattr(long, attribute))


def test_lru_cache_short_form_same_as_long_form():
    """`lru_cache(function)` and `lru_cache()(function)` must behave the same (all parameters at their defaults)."""
    seen_short, seen_long = [], []

    def user_short(x):
        seen_short.append(x)
        return (x, x * 2)

    def user_long(x):
        seen_long.append(x)
        return (x, x * 2)

    short = lru_cache(user_short)
    long = lru_cache()(user_long)
    for i in range(131):
        assert _outcome(short, i) == _outcome(long, i)
    assert seen_short == seen_long
    for attribute in ("cache_info", "cache_parameters"):
        if hasattr(short, attribute) or hasattr(long, attribute):
            assert _outcome(getattr(short, attribute)) == _outcome(getattr(long, attribute))


def test_mru_cache_short_form_same_as_long_form():
    """`mru_cache(function)` and `mru_cache()(function)` must behave the same (all parameters at their defaults)."""
    seen_short, seen_long = [], []

    def user_short(x):
        seen_short.append(x)
        return (x, x * 2)

    def user_long(x):
        seen_long.append(x)
        return (x, x * 2)

    short = mru_cache(user_short)
    long = mru_cache()(user_long)
    for i in range(131):
        assert _outcome(short, i) == _outcome(long, i)
    assert seen_short == seen_long
    for attribute in ("cache_info", "cache_parameters"):
        if hasattr(short, attribute) or hasattr(long, attribute):
            assert _outcome(getattr(short, attribute)) == _outcome(getattr(long, attribute))


def test_rr_cache_short_form_same_as_long_form():
    """`rr_cache(function)` and `rr_cache()(function)` must behave the same (all parameters at their defaults)."""
    seen_short, seen_long = [], []

    def user_short(x):
        seen_short.append(x)
        return (x, x * 2)

    def user_long(x):
        seen_long.append(x)
        return (x, x * 2)

    short = rr_cache(user_short)
    long = rr_cache()(user_long)
    for i in range(131):
        assert _outcome(short, i) == _outcome(long, i)
    assert seen_short == seen_long
    for attribute in ("cache_info", "cache_parameters"):
        if hasattr(short, attribute) or hasattr(long, attribute):
            assert _outcome(getattr(short, attribute)) == _outcome(getattr(long, attribute))


def test_ttl_cache_short_form_same_as_long_form():
    """`ttl_cache(function)` and `ttl_cache()(function)` must behave the same (all parameters at their defaults)."""
    seen_short, seen_long = [], []

    def user_short(x):
        seen_short.append(x)
        return (x, x * 2)

    def user_long(x):
        seen_long.append(x)
        return (x, x * 2)

    short = ttl_cache(user_short)
    long = ttl_cache()(user_long)
    for i in range(131):
        assert _outcome(short, i) == _outcome(long, i)
    assert seen_short == seen_long
    for attribute in ("cache_info", "cache_parameters"):
        if hasattr(short, attribute) or hasattr(long, attribute):
            assert _outcome(getattr(short, attribute)) == _outcome(getattr(long, attribute))
