from sortedcontainers import SortedKeyList
from operator import itemgetter


def test_delete_empty_list():
    """Test that empty list has expected initial state."""
    slt = SortedKeyList()
    assert slt._len == 0
    assert slt._lists == []
    assert slt._keys == []
    assert slt._maxes == []


def test_delete_single_element():
    """Test deleting the only element triggers list combination logic."""
    slt = SortedKeyList([5])
    slt.remove(5)
    # After deletion: len should be 0, lists/keys/maxes should all be empty
    assert slt._len == 0
    assert list(slt) == []
    assert slt._lists == []
    assert slt._keys == []
    assert slt._maxes == []


def test_delete_two_elements():
    """Test deleting from a list with two elements."""
    slt = SortedKeyList([1, 2])
    slt.remove(1)
    # After deletion: len should be 1
    assert slt._len == 1
    assert list(slt) == [2]


def test_delete_three_elements():
    """Test deleting from a list with three elements."""
    slt = SortedKeyList([1, 2, 3])
    slt.remove(2)
    # After deletion: len should be 2
    assert slt._len == 2
    assert list(slt) == [1, 3]


def test_delete_with_key_function():
    """Test deletion with a key function (modulo)."""
    def modulo(val):
        return val % 10
    
    slt = SortedKeyList([3, 13, 2, 12], key=modulo)
    slt.remove(3)
    # After deletion: len should be 3, elements should be sorted by key
    assert slt._len == 3
    assert list(slt) == [2, 12, 13]


def test_delete_last_position():
    """Test deleting the last element from the list."""
    slt = SortedKeyList([1, 2, 3, 4, 5])
    slt.remove(5)
    # After deletion: len should be 4
    assert slt._len == 4
    assert list(slt) == [1, 2, 3, 4]


def test_delete_multiple_times():
    """Test multiple deletions in sequence."""
    slt = SortedKeyList([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    slt.remove(5)
    slt.remove(3)
    slt.remove(10)
    # After three deletions: len should be 7
    assert slt._len == 7
    assert list(slt) == [1, 2, 4, 6, 7, 8, 9]


def test_delete_with_custom_key():
    """Test deletion with a custom key function (itemgetter)."""
    slt = SortedKeyList([(3, 'c'), (1, 'a'), (2, 'b')], key=itemgetter(0))
    slt.remove((2, 'b'))
    # After deletion: len should be 2, sorted by first element of tuple
    assert slt._len == 2
    assert list(slt) == [(1, 'a'), (3, 'c')]