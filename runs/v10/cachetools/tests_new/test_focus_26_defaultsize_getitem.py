import pytest
from cachetools import _DefaultSize


def test_default_size_getitem_returns_one():
    """Test that __getitem__ returns 1 as documented."""
    ds = _DefaultSize()
    result = ds[None]
    assert result == 1, "Expected __getitem__ to return 1"


def test_default_size_getitem_with_integer_keys():
    """Test __getitem__ with integer keys."""
    ds = _DefaultSize()
    assert ds[0] == 1
    assert ds[1] == 1
    assert ds[2] == 1


def test_default_size_getitem_with_string_keys():
    """Test __getitem__ with string keys."""
    ds = _DefaultSize()
    assert ds[""] == 1
    assert ds["key"] == 1


def test_default_size_getitem_with_none_key():
    """Test __getitem__ with None key."""
    ds = _DefaultSize()
    assert ds[None] == 1


def test_default_size_getitem_with_list_keys():
    """Test __getitem__ with various list keys."""
    ds = _DefaultSize()
    assert ds[[]] == 1
    assert ds[[1, 2, 3]] == 1


def test_default_size_getitem_multiple_independent_calls():
    """Test that __getitem__ can be called multiple times independently."""
    ds = _DefaultSize()
    result1 = ds[0]
    result2 = ds[1]
    result3 = ds[2]
    assert result1 == 1
    assert result2 == 1
    assert result3 == 1
    # Verify they're the same object (singleton-like behavior)
    assert result1 is result2 is result3


def test_default_size_getitem_boundary_values():
    """Test __getitem__ with boundary values [0, 1, 2]."""
    ds = _DefaultSize()
    # Boundary 0
    assert ds[0] == 1
    # Boundary 1
    assert ds[1] == 1
    # Boundary 2
    assert ds[2] == 1


def test_default_size_getitem_with_tuple_keys():
    """Test __getitem__ with tuple keys."""
    ds = _DefaultSize()
    assert ds[()] == 1
    assert ds[(1, 2)] == 1