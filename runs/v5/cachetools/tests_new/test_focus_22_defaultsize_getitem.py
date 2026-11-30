import pytest
from cachetools import _DefaultSize


def test_defaultsize_getitem_basic():
    """Test that __getitem__ returns a value for any input."""
    ds = _DefaultSize()
    result = ds["test_key"]
    assert result == 1


def test_defaultsize_getitem_with_zero():
    """Test boundary value 0."""
    ds = _DefaultSize()
    result = ds[0]
    assert result == 1


def test_defaultsize_getitem_with_one():
    """Test boundary value 1."""
    ds = _DefaultSize()
    result = ds[1]
    assert result == 1


def test_defaultsize_getitem_with_two():
    """Test boundary value 2."""
    ds = _DefaultSize()
    result = ds[2]
    assert result == 1


def test_defaultsize_getitem_with_none():
    """Test with None as key."""
    ds = _DefaultSize()
    result = ds[None]
    assert result == 1


def test_defaultsize_getitem_with_empty_string():
    """Test with empty string as key."""
    ds = _DefaultSize()
    result = ds[""]
    assert result == 1


def test_defaultsize_getitem_multiple_times():
    """Test that multiple calls return consistent values."""
    ds = _DefaultSize()
    result1 = ds["key1"]
    result2 = ds["key2"]
    result3 = ds["key3"]
    assert result1 == result2 == result3 == 1


def test_defaultsize_getitem_with_negative():
    """Test with negative value as key."""
    ds = _DefaultSize()
    result = ds[-1]
    assert result == 1