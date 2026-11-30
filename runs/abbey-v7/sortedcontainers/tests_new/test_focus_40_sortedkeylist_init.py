from sortedcontainers import SortedKeyList

def test_init_empty_no_key():
    """Test initialization with no iterable and default key."""
    slt = SortedKeyList()
    assert list(slt) == []
    assert slt.key is not None

def test_init_empty_with_key():
    """Test initialization with no iterable and custom key."""
    from operator import neg
    slt = SortedKeyList(key=neg)
    assert list(slt) == []
    assert slt.key == neg

def test_init_with_iterable():
    """Test initialization with iterable and default key."""
    slt = SortedKeyList([3, 1, 2])
    assert list(slt) == [1, 2, 3]

def test_init_with_iterable_and_key():
    """Test initialization with iterable and custom key."""
    from operator import neg
    slt = SortedKeyList([3, 1, 2], key=neg)
    assert list(slt) == [3, 2, 1]
    assert slt.key == neg

def test_init_single_element():
    """Test initialization with single element."""
    slt = SortedKeyList([42])
    assert list(slt) == [42]

def test_init_empty_iterable():
    """Test initialization with empty iterable."""
    slt = SortedKeyList([])
    assert list(slt) == []

def test_init_default_key_is_identity():
    """Test that default key behaves as identity function."""
    slt = SortedKeyList([3, 1, 2])
    assert list(slt) == [1, 2, 3]
