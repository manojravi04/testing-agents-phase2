import pytest
from cachetools import _DefaultSize


def test_defaultsize_getitem_with_string_key():
    """Test __getitem__ with a string key.
    
    The key parameter should be ignored and return the default value.
    """
    ds = _DefaultSize()
    result = ds["string_key"]
    assert result == 1


def test_defaultsize_getitem_with_none_key():
    """Test __getitem__ with None as the key.
    
    Edge case: None should be handled without error.
    """
    ds = _DefaultSize()
    result = ds[None]
    assert result == 1


def test_defaultsize_getitem_with_float_key():
    """Test __getitem__ with a float key.
    
    Edge case: float key should be handled without error.
    """
    ds = _DefaultSize()
    result = ds[3.14]
    assert result == 1


def test_defaultsize_getitem_with_empty_key():
    """Test __getitem__ with an empty key.
    
    Edge case: empty string key should be handled without error.
    """
    ds = _DefaultSize()
    result = ds[""]
    assert result == 1


def test_defaultsize_getitem_with_tuple_key():
    """Test __getitem__ with a tuple key.
    
    Edge case: tuple key should be handled without error.
    """
    ds = _DefaultSize()
    result = ds[(1, 2, 3)]
    assert result == 1


def test_defaultsize_getitem_long_sequence_of_operations():
    """Test __getitem__ with a long sequence of operations.
    
    Verify the class handles many consecutive calls correctly.
    """
    ds = _DefaultSize()
    # Make 100 calls with various keys
    for i in range(100):
        result = ds[i]
        assert result == 1
    # Verify state is still consistent
    assert ds[0] == 1
    assert ds[50] == 1
    assert ds[99] == 1


def test_defaultsize_getitem_alternating_keys():
    """Test __getitem__ with alternating key patterns.
    
    Verify the class works correctly with different key patterns.
    """
    ds = _DefaultSize()
    # Alternate between different key types
    keys = [0, 1, "a", None, 2.5, ""]
    for key in keys:
        result = ds[key]
        assert result == 1
    # Verify all returned values are consistent
    assert keys[0] in [0, 1, "a", None, 2.5, ""]
    assert keys[1] in [0, 1, "a", None, 2.5, ""]


def test_defaultsize_getitem_many_different_keys():
    """Test __getitem__ with many different key values.
    
    Verify the class returns the same value regardless of key variety.
    """
    ds = _DefaultSize()
    # Test with a wide variety of keys
    all_keys = list(range(20)) + ["key1", "key2", None, 1.5, -100, 100]
    for key in all_keys:
        result = ds[key]
        assert result == 1
    # Verify consistency across all keys
    for key in all_keys:
        assert ds[key] == 1