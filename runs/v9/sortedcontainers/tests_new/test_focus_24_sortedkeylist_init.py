from operator import neg, itemgetter
from sortedcontainers import SortedKeyList

def test_init_no_iterable_key_identity():
    """Test __init__ with no iterable and default key."""
    skl = SortedKeyList()
    assert skl._offset == 0
    assert skl._len == 0
    assert skl._lists == []
    assert skl._keys == []
    assert skl._maxes == []
    assert skl._index == []

def test_init_with_iterable_key_identity():
    """Test __init__ with iterable and default key."""
    skl = SortedKeyList([3, 1, 2])
    assert skl._offset == 0
    assert list(skl) == [1, 2, 3]
    assert skl._len == 3

def test_init_with_iterable_key_neg():
    """Test __init__ with iterable and neg key function.
    
    With neg key, values are sorted in descending order by their negated value.
    Original: [3, 1, 2]
    Negated: [-3, -1, -2]
    Sorted by negated: [-3, -2, -1] which corresponds to [3, 2, 1]
    """
    skl = SortedKeyList([3, 1, 2], key=neg)
    assert skl._offset == 0
    assert list(skl) == [3, 2, 1]
    assert skl.key == neg

def test_init_empty_iterable():
    """Test __init__ with empty list as iterable."""
    skl = SortedKeyList([])
    assert skl._offset == 0
    assert skl._len == 0
    assert list(skl) == []

def test_init_single_element():
    """Test __init__ with single element."""
    skl = SortedKeyList([42])
    assert skl._offset == 0
    assert skl._len == 1
    assert list(skl) == [42]

def test_init_key_preserved():
    """Test that key function is preserved after initialization."""

    def my_key(x):
        return x * 2
    skl = SortedKeyList([1, 5, 3], key=my_key)
    assert skl.key == my_key
    assert list(skl) == [1, 3, 5]
    assert skl._offset == 0

def test_init_large_iterable():
    """Test __init__ with larger iterable to ensure _offset is 0."""
    skl = SortedKeyList(range(100), key=lambda x: x % 10)
    assert skl._offset == 0
    assert skl._len == 100
