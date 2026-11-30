import pytest
import cachetools.keys


def test_typedkey_positional_different_types():
    """typedkey should produce different keys for positional args of different types."""
    key_int = cachetools.keys.typedkey(3)
    key_float = cachetools.keys.typedkey(3.0)
    key_str = cachetools.keys.typedkey("3")
    
    # Different types should yield different keys
    assert key_int != key_float
    assert key_int != key_str
    assert key_float != key_str


def test_typedkey_kwargs_different_types():
    """typedkey should produce different keys for kwargs of different types."""
    key_int = cachetools.keys.typedkey(a=3)
    key_float = cachetools.keys.typedkey(a=3.0)
    key_str = cachetools.keys.typedkey(a="3")
    
    # Different types should yield different keys
    assert key_int != key_float
    assert key_int != key_str
    assert key_float != key_str


def test_typedkey_mixed_args():
    """typedkey should handle both positional and keyword arguments."""
    key1 = cachetools.keys.typedkey(1, a=2)
    key2 = cachetools.keys.typedkey(1.0, a=2.0)
    key3 = cachetools.keys.typedkey("1", a="2")
    
    # Different types should yield different keys
    assert key1 != key2
    assert key1 != key3
    assert key2 != key3


def test_typedkey_empty_args():
    """typedkey should work with no arguments."""
    key = cachetools.keys.typedkey()
    
    # Key should be a tuple (hashable)
    assert isinstance(key, tuple)
    # Key should be hashable
    hash(key)


def test_typedkey_empty_kwargs():
    """typedkey should work with only positional arguments."""
    key = cachetools.keys.typedkey(1, 2, 3)
    
    # Key should be a tuple
    assert isinstance(key, tuple)
    # Key should be hashable
    hash(key)


def test_typedkey_empty_positional():
    """typedkey should work with only keyword arguments."""
    key = cachetools.keys.typedkey(a=1, b=2)
    
    # Key should be a tuple
    assert isinstance(key, tuple)
    # Key should be hashable
    hash(key)


def test_typedkey_keyword_ordering():
    """typedkey should sort keyword arguments by key."""
    # kwargs are sorted by key, so order of passing shouldn't matter
    key1 = cachetools.keys.typedkey(a=1, z=2)
    key2 = cachetools.keys.typedkey(z=2, a=1)
    
    # Same args/kwargs in different order should produce same key
    assert key1 == key2


def test_typedkey_type_consistency():
    """typedkey should consistently add type information to the key."""
    key1 = cachetools.keys.typedkey(1)
    key2 = cachetools.keys.typedkey(1)
    key3 = cachetools.keys.typedkey(1.0)
    
    # Same args should produce same key
    assert key1 == key2
    # Different types should produce different keys
    assert key1 != key3