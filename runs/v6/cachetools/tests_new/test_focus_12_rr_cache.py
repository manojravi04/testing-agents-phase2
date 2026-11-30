"""Tests for rr_cache focusing on unchecked lines and edge cases."""
import pytest
from cachetools.func import rr_cache

def test_rr_cache_basic():
    """Test basic rr_cache decorator with default maxsize."""

    @rr_cache()
    def f(x):
        return x * 2
    assert f(1) == 2
    assert f(1) == 2

def test_rr_cache_custom_maxsize():
    """Test rr_cache with custom maxsize value."""

    @rr_cache(maxsize=2)
    def f(x):
        return x * 2
    assert f(1) == 2
    assert f(2) == 4
    assert f(3) == 6

def test_rr_cache_typed_true():
    """Test rr_cache with typed=True parameter."""

    @rr_cache(typed=True)
    def f(x):
        return x * 2
    assert f(1) == 2
    assert f(1) == 2
