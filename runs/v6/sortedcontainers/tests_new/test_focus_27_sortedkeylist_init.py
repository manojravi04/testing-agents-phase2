from operator import neg, itemgetter
from sortedcontainers import SortedKeyList


def test_init_empty_with_default_key():
    """Test initialization with no arguments uses default key (identity)."""
    slt = SortedKeyList()
    assert slt.key is not None
    assert len(slt) == 0


def test_init_empty_with_custom_key():
    """Test initialization with no arguments but custom key."""
    slt = SortedKeyList(key=neg)
    assert slt.key is neg
    assert len(slt) == 0


def test_init_with_iterable_and_default_key():
    """Test initialization with iterable and default key (identity)."""
    slt = SortedKeyList([3, 1, 2])
    # With identity key, list should be sorted in ascending order
    assert list(slt) == [1, 2, 3]
    assert len(slt) == 3


def test_init_with_iterable_and_custom_key():
    """Test initialization with iterable and custom key function."""
    slt = SortedKeyList([3, 1, 2], key=neg)
    # With neg key, list should be sorted by negated values: 3->-3, 1->-1, 2->-2
    # So order should be: 3, 2, 1 (descending original values)
    assert list(slt) == [3, 2, 1]
    assert slt.key is neg
    assert len(slt) == 3


def test_init_with_single_element():
    """Test initialization with single element."""
    slt = SortedKeyList([42])
    assert list(slt) == [42]
    assert len(slt) == 1


def test_init_with_empty_iterable():
    """Test initialization with empty list."""
    slt = SortedKeyList([])
    assert list(slt) == []
    assert len(slt) == 0


def test_init_key_attribute_preserved():
    """Test that key attribute is preserved after initialization."""
    key_func = itemgetter(0)
    slt = SortedKeyList([(3, 'a'), (1, 'b'), (2, 'c')], key=key_func)
    assert slt.key is key_func
    # Should be sorted by first element of tuples
    assert list(slt) == [(1, 'b'), (2, 'c'), (3, 'a')]


def test_init_with_generator():
    """Test initialization with generator expression."""
    def gen():
        yield 3
        yield 1
        yield 2
    
    slt = SortedKeyList(gen())
    assert list(slt) == [1, 2, 3]
    assert len(slt) == 3


def test_init_with_none_iterable():
    """Test initialization with None as iterable (should use default)."""
    slt = SortedKeyList(key=neg)
    assert list(slt) == []
    assert slt.key is neg