from operator import neg
from sortedcontainers import SortedKeyList


def test_init_empty_with_key():
    """Test that SortedKeyList initializes correctly with key function and no iterable."""
    skl = SortedKeyList(key=neg)
    assert skl.key == neg
    assert list(skl) == []
    skl._check()


def test_init_with_iterable_default_key():
    """Test SortedKeyList with iterable and default identity key."""
    skl = SortedKeyList([3, 1, 2])
    assert skl.key is not None
    assert list(skl) == [1, 2, 3]
    skl._check()


def test_init_with_iterable_key_function():
    """Test SortedKeyList with iterable and key function."""
    # With neg key, [3, 1, 2] should become [3, 2, 1] because neg(3)=-3, neg(2)=-2, neg(1)=-1
    skl = SortedKeyList([3, 1, 2], key=neg)
    assert list(skl) == [3, 2, 1]
    assert skl.key == neg
    skl._check()


def test_init_empty_default():
    """Test SortedKeyList with no arguments (defaults)."""
    skl = SortedKeyList()
    assert list(skl) == []
    assert skl.key is not None
    skl._check()


def test_init_single_value():
    """Test SortedKeyList with single value."""
    skl = SortedKeyList([42])
    assert list(skl) == [42]
    skl._check()


def test_init_single_value_with_key():
    """Test SortedKeyList with single value and key function."""
    skl = SortedKeyList([42], key=neg)
    assert list(skl) == [42]
    assert skl.key == neg
    skl._check()


def test_init_empty_iterable():
    """Test SortedKeyList with empty list as iterable."""
    skl = SortedKeyList([])
    assert list(skl) == []
    assert skl._len == 0
    assert skl._lists == []
    assert skl._keys == []
    assert skl._maxes == []
    assert skl._index == []
    skl._check()


def test_init_with_duplicate_values():
    """Test SortedKeyList handles duplicate values correctly."""
    skl = SortedKeyList([1, 1, 2, 2, 3])
    assert list(skl) == [1, 1, 2, 2, 3]
    assert len(skl) == 5
    skl._check()


def test_init_with_key_duplicates():
    """Test SortedKeyList with duplicates when key function is applied."""
    # With neg key, [1, 2, 1, 2] should maintain order based on neg values
    skl = SortedKeyList([1, 2, 1, 2], key=neg)
    # neg(1)=-1, neg(2)=-2, so sorted by neg: -2, -2, -1, -1 -> 2, 2, 1, 1
    assert list(skl) == [2, 2, 1, 1]
    assert len(skl) == 4
    skl._check()


def test_init_preserves_key_attribute():
    """Test that the key attribute is properly set after initialization."""
    def my_key(x):
        return x * 2
    
    skl = SortedKeyList([1, 2, 3], key=my_key)
    assert skl.key == my_key
    assert list(skl) == [1, 2, 3]
    skl._check()


def test_init_with_none_iterable():
    """Test that None as iterable is treated same as no iterable."""
    skl1 = SortedKeyList()
    skl2 = SortedKeyList(None)
    assert list(skl1) == list(skl2)
    assert skl1._len == 0
    assert skl2._len == 0
    skl1._check()
    skl2._check()