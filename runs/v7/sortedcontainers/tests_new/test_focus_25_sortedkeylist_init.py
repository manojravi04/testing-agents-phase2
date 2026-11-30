from sortedcontainers import SortedKeyList
from operator import neg


def test_init_empty_no_args():
    """Test initialization with no arguments (empty list)."""
    skl = SortedKeyList()
    assert list(skl) == []
    assert skl.key is not None


def test_init_empty_with_empty_iterable():
    """Test initialization with an empty list as iterable."""
    skl = SortedKeyList([])
    assert list(skl) == []


def test_init_with_key_only():
    """Test initialization with key function but no iterable."""
    skl = SortedKeyList(key=neg)
    assert list(skl) == []
    assert skl.key == neg


def test_init_with_iterable_only():
    """Test initialization with iterable but no key (identity)."""
    skl = SortedKeyList([3, 1, 2])
    assert list(skl) == [1, 2, 3]


def test_init_with_iterable_and_key():
    """Test initialization with iterable and key function."""
    # With key=neg, values are sorted by negative value
    # [3, 1, 2] -> neg gives [-3, -1, -2] -> sorted: [-3, -2, -1] -> values: [3, 2, 1]
    skl = SortedKeyList([3, 1, 2], key=neg)
    assert list(skl) == [3, 2, 1]
    assert skl.key == neg


def test_init_single_element():
    """Test initialization with a single element."""
    skl = SortedKeyList([42])
    assert list(skl) == [42]


def test_init_single_element_with_key():
    """Test initialization with single element and key function."""
    skl = SortedKeyList([100], key=neg)
    assert list(skl) == [100]
    assert skl.key == neg


def test_init_two_elements():
    """Test initialization with two elements."""
    skl = SortedKeyList([5, 1])
    assert list(skl) == [1, 5]