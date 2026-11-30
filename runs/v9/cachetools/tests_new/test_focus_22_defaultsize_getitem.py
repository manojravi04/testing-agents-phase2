import pytest
from cachetools import _DefaultSize


def test_defaultsize_getitem_returns_one():
    """Test that __getitem__ returns the default size value.
    
    The __getitem__ method should return a size value for cache operations.
    Based on the implementation, it returns 1 as the default.
    """
    ds = _DefaultSize()
    result = ds[0]
    assert result == 1


def test_defaultsize_getitem_consistency():
    """Test that __getitem__ returns consistent values across multiple calls.
    
    Multiple calls with the same or different keys should return the same value.
    """
    ds = _DefaultSize()
    # Each call should return the same value regardless of key
    assert ds[0] == 1
    assert ds[1] == 1
    assert ds[2] == 1
    assert ds[0] == ds[1] == ds[2]


def test_defaultsize_getitem_with_zero_key():
    """Test __getitem__ with zero as the key value.
    
    Boundary test: key value of 0 should be handled correctly.
    """
    ds = _DefaultSize()
    # Test with key 0 (boundary value)
    result = ds[0]
    assert result == 1


def test_defaultsize_getitem_with_one_key():
    """Test __getitem__ with one as the key value.
    
    Boundary test: key value of 1 should be handled correctly.
    """
    ds = _DefaultSize()
    # Test with key 1 (boundary value)
    result = ds[1]
    assert result == 1


def test_defaultsize_getitem_with_two_key():
    """Test __getitem__ with two as the key value.
    
    Boundary test: key value of 2 should be handled correctly.
    """
    ds = _DefaultSize()
    # Test with key 2 (boundary value)
    result = ds[2]
    assert result == 1


def test_defaultsize_getitem_multiple_instances():
    """Test that different _DefaultSize instances return the same value.
    
    Each instance should provide the same default size value.
    """
    ds1 = _DefaultSize()
    ds2 = _DefaultSize()
    ds3 = _DefaultSize()
    assert ds1[0] == 1
    assert ds2[0] == 1
    assert ds3[0] == 1
    assert ds1[0] == ds2[0] == ds3[0]


def test_defaultsize_getitem_state_after_calls():
    """Test that the object state remains consistent after multiple calls.
    
    Multiple calls to __getitem__ should not affect the object's state.
    """
    ds = _DefaultSize()
    # Call multiple times
    ds[0]
    ds[1]
    ds[2]
    # State should still be valid
    assert ds[0] == 1
    assert ds[1] == 1
    assert ds[2] == 1


def test_defaultsize_getitem_negative_key():
    """Test __getitem__ with a negative key value.
    
    Edge case: negative key should be handled without error.
    """
    ds = _DefaultSize()
    # Test with negative key
    result = ds[-1]
    assert result == 1