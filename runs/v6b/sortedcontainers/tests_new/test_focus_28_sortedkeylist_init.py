from operator import neg, itemgetter
from sortedcontainers import SortedKeyList

def test_init_empty():
    """Test initialization with empty iterable."""
    slt = SortedKeyList()
    assert list(slt) == []

def test_init_none():
    """Test initialization with None iterable (same as no iterable)."""
    slt = SortedKeyList(None)
    assert list(slt) == []

def test_init_with_key():
    """Test initialization with custom key function."""
    slt = SortedKeyList([3, 1, 2], key=neg)
    assert list(slt) == [3, 2, 1]
    assert slt.key == neg

def test_init_with_identity_key():
    """Test initialization with default identity key."""
    slt = SortedKeyList([3, 1, 2])
    assert list(slt) == [1, 2, 3]

def test_init_with_complex_key():
    """Test initialization with itemgetter key function."""
    slt = SortedKeyList([(1, 'a'), (2, 'b'), (1, 'c')], key=itemgetter(0))
    assert list(slt) == [(1, 'a'), (1, 'c'), (2, 'b')]

def test_init_with_duplicates():
    """Test initialization with duplicate values."""
    slt = SortedKeyList([1, 1, 2, 2, 3], key=lambda x: x * 2)
    assert list(slt) == [1, 1, 2, 2, 3]

def test_init_key_preserved():
    """Test that key function is preserved after initialization."""

    def my_key(x):
        return x % 10
    slt = SortedKeyList([5, 15, 25], key=my_key)
    assert slt.key == my_key
