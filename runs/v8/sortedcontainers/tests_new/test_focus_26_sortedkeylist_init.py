from operator import neg
from sortedcontainers import SortedKeyList


def test_init_empty_with_key():
    """Test initialization with empty iterable and key function."""
    skl = SortedKeyList(key=neg)
    assert list(skl) == []
    assert skl.key == neg


def test_init_with_values_and_key():
    """Test initialization with values and key function from docstring example."""
    skl = SortedKeyList([3, 1, 2], key=neg)
    # With key=neg: neg(3)=-3, neg(1)=-1, neg(2)=-2
    # Sorted order: -3, -2, -1 corresponds to values 3, 2, 1
    assert list(skl) == [3, 2, 1]
    assert skl.key == neg


def test_init_default_key():
    """Test initialization with default identity key function."""
    skl = SortedKeyList([3, 1, 2])
    # Default key is identity, so sorted order is 1, 2, 3
    assert list(skl) == [1, 2, 3]
    assert skl.key is not None


def test_init_empty_default():
    """Test initialization with empty iterable and default key."""
    skl = SortedKeyList()
    assert list(skl) == []
    assert skl.key is not None


def test_init_with_iterable():
    """Test initialization with iterable argument."""
    skl = SortedKeyList(iterable=[5, 2, 8, 1])
    assert list(skl) == [1, 2, 5, 8]


def test_init_with_key_and_empty_iterable():
    """Test initialization with key function but no values."""
    skl = SortedKeyList(iterable=[], key=neg)
    assert list(skl) == []
    assert skl.key == neg


def test_init_multiple_values():
    """Test initialization with multiple values and key function."""
    skl = SortedKeyList([10, 20, 5, 15, 25], key=neg)
    # neg(10)=-10, neg(20)=-20, neg(5)=-5, neg(15)=-15, neg(25)=-25
    # Sorted: -25, -20, -15, -10, -5 => values 25, 20, 15, 10, 5
    assert list(skl) == [25, 20, 15, 10, 5]


def test_init_with_single_value():
    """Test initialization with single value."""
    skl = SortedKeyList([42], key=neg)
    assert list(skl) == [42]