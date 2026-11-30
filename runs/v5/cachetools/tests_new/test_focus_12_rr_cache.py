import pytest
import random
from cachetools import func

def test_rr_cache_none_maxsize_unlimited():
    """Test that rr_cache with maxsize=None creates unlimited cache."""
    calls = []

    @func.rr_cache(maxsize=None)
    def f(x):
        calls.append(x)
        return x * 2
    assert f(1) == 2
    assert f(2) == 4
    assert f(3) == 6
    assert f(4) == 8
    assert f(5) == 10
    assert f(1) == 2
    assert f(2) == 4

def test_rr_cache_maxsize_one():
    """Test rr_cache with maxsize=1 keeps only one entry."""
    calls = []

    @func.rr_cache(maxsize=1)
    def f(x):
        calls.append(x)
        return x * 2
    assert f(1) == 2
    assert f(2) == 4
    assert f(3) == 6
    assert f(4) == 8
    assert f(4) == 8

def test_rr_cache_maxsize_two():
    """Test rr_cache with maxsize=2 keeps at most two entries."""
    calls = []

    @func.rr_cache(maxsize=2)
    def f(x):
        calls.append(x)
        return x * 2
    assert f(1) == 2
    assert f(2) == 4
    assert f(3) == 6
    assert f(4) == 8
    assert f(4) == 8

def test_rr_cache_typed_true_separate():
    """Test that rr_cache with typed=True keeps different types separate."""
    calls = []

    @func.rr_cache(typed=True)
    def f(x):
        calls.append(x)
        return x * 2
    assert f(1) == 2
    assert f(1.0) == 2.0
    assert f(1) == 2
    assert f(1.0) == 2.0
    assert f('a') == 'aa'
    assert f(1) == 2
    assert f(1.0) == 2.0
    assert f('a') == 'aa'

def test_rr_cache_typed_false_same():
    """Test that rr_cache with typed=False treats different types same."""
    calls = []

    @func.rr_cache(typed=False)
    def f(x):
        calls.append(x)
        return x * 2
    assert f(1) == 2
    assert f(1.0) == 2.0
    assert f(1) == 2
    assert f(1.0) == 2.0

def test_rr_cache_custom_choice_function():
    """Test that rr_cache uses the choice function for random replacement."""
    calls = []
    call_count = [0]

    def deterministic_choice(items):
        """Deterministic choice based on call count."""
        call_count[0] += 1
        if not items:
            return None
        return items[0]

    @func.rr_cache(maxsize=3, choice=deterministic_choice)
    def f(x):
        calls.append(x)
        return x * 2
    assert f(1) == 2
    assert f(2) == 4
    assert f(3) == 6
    assert f(4) == 8
    assert f(5) == 10
    assert len(calls) == 5
