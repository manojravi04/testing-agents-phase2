from operator import neg, itemgetter
from sortedcontainers import SortedKeyList, SortedList
import pytest


def test_init_empty_default_key():
    """Test initialization with no arguments and default key."""
    slt = SortedKeyList()
    assert isinstance(slt, SortedList)
    assert isinstance(slt, SortedKeyList)
    assert list(slt) == []


def test_init_with_iterable_default_key():
    """Test initialization with iterable and default key (identity)."""
    slt = SortedKeyList([3, 1, 2])
    # Default key is identity, so list should be sorted in ascending order
    assert list(slt) == [1, 2, 3]


def test_init_with_custom_key_function():
    """Test initialization with custom key function from documentation."""
    slt = SortedKeyList([3, 1, 2], key=neg)
    # With neg key, values are sorted by their negated values
    # neg(3)=-3, neg(2)=-2, neg(1)=-1, so order is 3, 2, 1
    assert list(slt) == [3, 2, 1]
    assert slt.key == neg


def test_init_with_empty_iterable():
    """Test initialization with empty list."""
    slt = SortedKeyList([])
    assert list(slt) == []


def test_init_with_single_element():
    """Test initialization with single element."""
    slt = SortedKeyList([42])
    assert list(slt) == [42]


def test_init_with_custom_key_and_iterable():
    """Test initialization with custom key and iterable."""
    slt = SortedKeyList([3, 1, 2, 4], key=neg)
    # With neg key: neg(4)=-4, neg(3)=-3, neg(2)=-2, neg(1)=-1
    # Sorted by neg values: 4, 3, 2, 1
    assert list(slt) == [4, 3, 2, 1]


def test_init_preserves_order_with_key():
    """Test that initialization with key produces correct order."""
    # Using itemgetter to extract second element from tuples
    slt = SortedKeyList([(1, 3), (2, 1), (3, 2)], key=itemgetter(1))
    # Sorted by second element: (2, 1), (3, 2), (1, 3)
    assert list(slt) == [(2, 1), (3, 2), (1, 3)]


def test_init_with_generator():
    """Test initialization with a generator."""
    slt = SortedKeyList((x * 2 for x in [3, 1, 2]))
    # Generator yields 6, 2, 4; sorted: 2, 4, 6
    assert list(slt) == [2, 4, 6]


def test_init_key_is_stored():
    """Test that the key function is properly stored."""
    def my_key(x):
        return -x
    
    slt = SortedKeyList([1, 2, 3], key=my_key)
    assert slt.key == my_key
    assert list(slt) == [3, 2, 1]