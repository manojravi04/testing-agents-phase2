from operator import neg, itemgetter
from sortedcontainers import SortedKeyList


def test_discard_value_not_found():
    """Discard should do nothing when value is not in list."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    skl.discard(10)
    assert skl == [1, 2, 3, 4, 5]


def test_discard_with_key_function():
    """Discard uses key function for comparison."""
    skl = SortedKeyList([5, 4, 3, 2, 1], key=neg)
    # With key=neg, values are ordered: 1, 2, 3, 4, 5 (neg values: -1, -2, -3, -4, -5)
    skl.discard(3)
    # After removing 3, list should be [5, 4, 2, 1]
    assert skl == [5, 4, 2, 1]


def test_discard_empty_list():
    """Discard on empty list should do nothing."""
    skl = SortedKeyList()
    skl.discard(5)
    assert skl == []


def test_discard_multiple_values():
    """Discard multiple values from list."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    skl.discard(2)
    skl.discard(4)
    assert skl == [1, 3, 5]


def test_discard_with_custom_key():
    """Discard with modulo key function."""
    def modulo(x):
        return x % 10
    
    skl = SortedKeyList([10, 20, 30, 1, 2, 3], key=modulo)
    # With modulo key, 10, 20, 30 all have key 0, so they're grouped
    # Order depends on original insertion for same key values
    skl.discard(20)
    assert 20 not in skl
    assert len(skl) == 5


def test_discard_duplicate_values():
    """Discard removes only one instance of duplicate value."""
    skl = SortedKeyList([1, 1, 1, 2, 3])
    skl.discard(1)
    assert skl == [1, 1, 2, 3]


def test_discard_key_function_ordering():
    """Discard respects key-based ordering."""
    skl = SortedKeyList([10, 20, 30, 40, 50], key=neg)
    # neg ordering: 50, 40, 30, 20, 10
    skl.discard(50)
    assert skl == [40, 30, 20, 10]


def test_discard_boundary_values():
    """Discard at boundaries of key range."""
    skl = SortedKeyList([-10, -5, 0, 5, 10])
    skl.discard(-10)  # minimum value
    skl.discard(10)   # maximum value
    assert skl == [-5, 0, 5]


def test_discard_with_itemgetter_key():
    """Discard with tuple and itemgetter key function."""
    data = [(1, 'a'), (2, 'b'), (3, 'c')]
    skl = SortedKeyList(data, key=itemgetter(0))
    skl.discard((2, 'b'))
    assert skl == [(1, 'a'), (3, 'c')]