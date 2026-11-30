import pytest
from cachetools import _DefaultSize


def test_default_size_getitem_returns_one():
    """Test that __getitem__ returns 1 as documented."""
    ds = _DefaultSize()
    assert ds[None] == 1


def test_default_size_getitem_with_string_key():
    """Test __getitem__ with a string key returns 1."""
    ds = _DefaultSize()
    assert ds["key"] == 1


def test_default_size_getitem_with_integer_key():
    """Test __getitem__ with an integer key returns 1."""
    ds = _DefaultSize()
    assert ds[0] == 1
    assert ds[1] == 1
    assert ds[2] == 1


def test_default_size_getitem_with_float_key():
    """Test __getitem__ with a float key returns 1."""
    ds = _DefaultSize()
    assert ds[0.5] == 1


def test_default_size_getitem_consistency():
    """Test that __getitem__ returns the same value consistently for all inputs."""
    ds = _DefaultSize()
    assert ds["a"] == ds["b"] == ds["c"] == 1
    assert ds[1] == ds[2] == ds[3] == 1
    assert ds[0] == 1


def test_default_size_getitem_multiple_calls():
    """Test __getitem__ returns 1 after multiple sequential calls."""
    ds = _DefaultSize()
    assert ds[1] == 1
    assert ds[2] == 1
    assert ds[3] == 1
    assert ds[4] == 1


def test_default_size_getitem_empty_input():
    """Test __getitem__ with empty inputs returns 1."""
    ds = _DefaultSize()
    assert ds[()] == 1
    assert ds[[]] == 1
    assert ds[{}] == 1