from operator import neg, itemgetter
from sortedcontainers import SortedKeyList


def test_init_empty_with_key():
    """Test initialization with empty iterable and key function."""
    skl = SortedKeyList(key=neg)
    assert skl.key == neg
    assert list(skl) == []


def test_init_with_data_and_key():
    """Test initialization with data and key function.
    
    With key=neg, values [3, 1, 2] should be sorted by negated values:
    neg(3)=-3, neg(1)=-1, neg(2)=-2
    Sorted by negated: -3, -2, -1 which corresponds to values 3, 2, 1
    """
    skl = SortedKeyList([3, 1, 2], key=neg)
    assert list(skl) == [3, 2, 1]


def test_init_with_identity_key():
    """Test initialization with default identity key.
    
    Default key is identity, so [3, 1, 2] should sort to [1, 2, 3].
    """
    skl = SortedKeyList([3, 1, 2])
    assert list(skl) == [1, 2, 3]


def test_init_with_none_iterable():
    """Test initialization with None as iterable (empty list)."""
    skl = SortedKeyList(iterable=None, key=neg)
    assert list(skl) == []


def test_init_with_empty_list():
    """Test initialization with empty list."""
    skl = SortedKeyList([])
    assert list(skl) == []
    assert skl._len == 0


def test_init_with_single_element():
    """Test initialization with single element."""
    skl = SortedKeyList([42], key=neg)
    assert list(skl) == [42]
    assert skl._len == 1


def test_init_key_attribute_set():
    """Test that key attribute is properly set."""
    key_func = itemgetter(1)
    skl = SortedKeyList(key=key_func)
    assert skl.key == key_func
    skl._check()


def test_init_with_complex_key():
    """Test initialization with a complex key function."""
    # Key extracts second element from tuple
    skl = SortedKeyList([(1, 'b'), (3, 'a'), (2, 'c')], key=itemgetter(1))
    # Sorted by second element: 'a', 'b', 'c'
    # Corresponding tuples: (3, 'a'), (1, 'b'), (2, 'c')
    assert list(skl) == [(3, 'a'), (1, 'b'), (2, 'c')]
    skl._check()