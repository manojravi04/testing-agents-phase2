import pytest
from cachetools import _DefaultSize


def test_default_size_getitem_with_empty_string():
    """Test __getitem__ with an empty string key."""
    ds = _DefaultSize()
    assert ds[""] == 1


def test_default_size_getitem_with_float_keys():
    """Test __getitem__ with float keys."""
    ds = _DefaultSize()
    assert ds[0.0] == 1
    assert ds[1.5] == 1
    assert ds[-3.14] == 1


def test_default_size_getitem_with_boolean_keys():
    """Test __getitem__ with boolean keys."""
    ds = _DefaultSize()
    assert ds[True] == 1
    assert ds[False] == 1


def test_default_size_getitem_with_complex_keys():
    """Test __getitem__ with complex number keys."""
    ds = _DefaultSize()
    assert ds[complex(1, 2)] == 1
    assert ds[complex(0, 0)] == 1


def test_default_size_getitem_with_large_integer_keys():
    """Test __getitem__ with large integer keys."""
    ds = _DefaultSize()
    assert ds[10**18] == 1
    assert ds[-10**18] == 1


def test_default_size_getitem_with_bytes_keys():
    """Test __getitem__ with bytes keys."""
    ds = _DefaultSize()
    assert ds[b""] == 1
    assert ds[b"hello"] == 1
    assert ds[bytes(range(256))] == 1


def test_default_size_getitem_with_frozenset_keys():
    """Test __getitem__ with frozenset keys."""
    ds = _DefaultSize()
    assert ds[frozenset()] == 1
    assert ds[frozenset([1, 2, 3])] == 1


def test_default_size_getitem_consistency_across_instances():
    """Test that all _DefaultSize instances return the same value."""
    ds1 = _DefaultSize()
    ds2 = _DefaultSize()
    ds3 = _DefaultSize()
    assert ds1["key"] == ds2["key"] == ds3["key"] == 1
    assert ds1[0] == ds2[0] == ds3[0] == 1
    assert ds1[None] == ds2[None] == ds3[None] == 1