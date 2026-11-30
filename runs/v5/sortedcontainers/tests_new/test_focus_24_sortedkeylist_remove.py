import pytest
from operator import neg, itemgetter
from sortedcontainers import SortedKeyList


def test_remove_basic():
    """Test basic removal from sorted-key list."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    assert skl == [1, 2, 3, 4, 5]
    skl.remove(3)
    assert skl == [1, 2, 4, 5]


def test_remove_with_key_function():
    """Test removal with a key function (negation)."""
    skl = SortedKeyList([1, 2, 3, 4, 5], key=neg)
    # With neg key: [5, 4, 3, 2, 1] (sorted by -value)
    assert skl == [5, 4, 3, 2, 1]
    skl.remove(5)
    assert skl == [4, 3, 2, 1]


def test_remove_value_not_in_list():
    """Test that ValueError is raised when value is not in list."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    with pytest.raises(ValueError) as exc_info:
        skl.remove(0)
    assert '0 not in list' in str(exc_info.value)


def test_remove_from_empty_list():
    """Test that ValueError is raised when list is empty."""
    skl = SortedKeyList()
    with pytest.raises(ValueError) as exc_info:
        skl.remove(1)
    assert '1 not in list' in str(exc_info.value)


def test_remove_all_values():
    """Test removing all values from list."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    skl.remove(1)
    skl.remove(2)
    skl.remove(3)
    skl.remove(4)
    skl.remove(5)
    assert skl == []
    assert len(skl) == 0


def test_remove_with_custom_key():
    """Test removal with custom key function."""
    def key_func(x):
        return x % 10
    
    skl = SortedKeyList([1, 11, 2, 12, 3, 13], key=key_func)
    # Sorted by key: [1, 2, 3, 11, 12, 13]
    assert skl == [1, 2, 3, 11, 12, 13]
    skl.remove(11)
    assert skl == [1, 2, 3, 12, 13]


def test_remove_with_itemgetter_key():
    """Test removal with itemgetter as key function."""
    items = [(1, 'a'), (2, 'b'), (3, 'c')]
    skl = SortedKeyList(items, key=itemgetter(0))
    assert skl == [(1, 'a'), (2, 'b'), (3, 'c')]
    skl.remove((2, 'b'))
    assert skl == [(1, 'a'), (3, 'c')]


def test_remove_multiple_sublists():
    """Test removal when value is in a sublist (multi-list structure)."""
    # Create a list that will have multiple sublists internally
    skl = SortedKeyList(range(100))
    # Remove from the beginning
    skl.remove(0)
    assert skl == list(range(1, 100))
    # Remove from the end
    skl.remove(99)
    assert skl == list(range(1, 99))