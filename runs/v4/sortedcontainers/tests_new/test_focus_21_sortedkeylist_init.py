from sortedcontainers import SortedKeyList


def test_init_empty_with_default_key():
    """Test initialization with no arguments and default key."""
    sl = SortedKeyList()
    assert len(sl) == 0


def test_init_empty_with_custom_key():
    """Test initialization with no arguments but custom key function."""
    def my_key(x):
        return x * 2
    sl = SortedKeyList(key=my_key)
    assert len(sl) == 0


def test_init_with_iterable():
    """Test initialization with an iterable and default key."""
    sl = SortedKeyList([3, 1, 2])
    assert len(sl) == 3
    assert list(sl) == [1, 2, 3]


def test_init_with_iterable_and_key():
    """Test initialization with iterable and key function."""
    sl = SortedKeyList([3, 1, 2], key=lambda x: -x)
    assert len(sl) == 3
    # With key=lambda x: -x, sorted order is by negated value
    # Original: [3, 1, 2] -> keys: [-3, -1, -2]
    # Sorted by keys: -3, -2, -1 -> values: 3, 2, 1
    assert list(sl) == [3, 2, 1]


def test_init_single_element():
    """Test initialization with a single element."""
    sl = SortedKeyList([42])
    assert len(sl) == 1
    assert list(sl) == [42]


def test_init_single_element_with_key():
    """Test initialization with single element and key function."""
    sl = SortedKeyList([10], key=lambda x: x % 5)
    assert len(sl) == 1
    assert list(sl) == [10]


def test_init_with_empty_iterable():
    """Test initialization with an empty iterable."""
    sl = SortedKeyList([])
    assert len(sl) == 0


def test_init_with_generator():
    """Test initialization with a generator."""
    def gen():
        yield 5
        yield 3
        yield 1
    sl = SortedKeyList(gen())
    assert len(sl) == 3
    assert list(sl) == [1, 3, 5]


def test_init_key_is_stored():
    """Test that the key function is stored and accessible."""
    def my_key(x):
        return x
    sl = SortedKeyList(key=my_key)
    assert sl.key is my_key