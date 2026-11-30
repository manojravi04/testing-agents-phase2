import pytest
import cachetools.keys

def test_hashkey_no_args_no_kwargs():
    """Test hashkey with no arguments - kwargs is falsy, goes to else branch."""
    key = cachetools.keys.hashkey()
    assert key is not None

def test_hashkey_only_positional_args():
    """Test hashkey with only positional arguments."""
    key1 = cachetools.keys.hashkey(1, 2, 3)
    key2 = cachetools.keys.hashkey(1, 2, 3)
    key3 = cachetools.keys.hashkey(1, 2, 4)
    assert key1 == key2
    assert key1 != key3
    assert key1 is not None

def test_hashkey_only_kwargs():
    """Test hashkey with only keyword arguments - kwargs is truthy."""
    key1 = cachetools.keys.hashkey(a=1, b=2)
    key2 = cachetools.keys.hashkey(a=1, b=2)
    key3 = cachetools.keys.hashkey(a=1, b=3)
    key4 = cachetools.keys.hashkey(a=2, b=1)
    assert key1 == key2
    assert key1 != key3
    assert key1 != key4
    assert key1 is not None

def test_hashkey_kwargs_sorted():
    """Test that kwargs are sorted before being used in hash."""
    key1 = cachetools.keys.hashkey(b=1, a=2)
    key2 = cachetools.keys.hashkey(a=2, b=1)
    key3 = cachetools.keys.hashkey(a=1, b=2)
    key4 = cachetools.keys.hashkey(b=2, a=1)
    assert key1 == key2
    assert key1 == key3
    assert key1 == key4
    assert key1 is not None

def test_hashkey_args_and_kwargs():
    """Test hashkey with both positional and keyword arguments."""
    key1 = cachetools.keys.hashkey(1, a=2)
    key2 = cachetools.keys.hashkey(1, a=2)
    key3 = cachetools.keys.hashkey(1, a=3)
    key4 = cachetools.keys.hashkey(2, a=2)
    assert key1 == key2
    assert key1 != key3
    assert key1 != key4
    assert key1 is not None

def test_hashkey_multiple_kwargs():
    """Test hashkey with multiple keyword arguments."""
    key1 = cachetools.keys.hashkey(a=1, b=2, c=3)
    key2 = cachetools.keys.hashkey(a=1, b=2, c=3)
    key3 = cachetools.keys.hashkey(a=1, b=2, c=4)
    assert key1 == key2
    assert key1 != key3
    assert key1 is not None

def test_hashkey_args_empty_kwargs():
    """Test hashkey with empty args and non-empty kwargs."""
    key1 = cachetools.keys.hashkey(a=1)
    key2 = cachetools.keys.hashkey(a=1)
    key3 = cachetools.keys.hashkey(a=2)
    assert key1 == key2
    assert key1 != key3
    assert key1 is not None
