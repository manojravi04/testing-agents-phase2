from sortedcontainers import SortedKeyList

def test_init_offset_zero_with_key():
    """Test that _offset is 0 even when key function is provided."""

    def my_key(x):
        return -x
    skl = SortedKeyList([5, 2, 8], key=my_key)
    assert skl._offset == 0
    assert list(skl) == [8, 5, 2]
    skl._check()

def test_init_with_generator():
    """Test initialization with a generator as iterable."""

    def gen():
        for i in range(5, 0, -1):
            yield i
    skl = SortedKeyList(gen())
    assert list(skl) == [1, 2, 3, 4, 5]
    assert skl._offset == 0
    skl._check()

def test_init_with_tuple():
    """Test initialization with a tuple as iterable."""
    skl = SortedKeyList((3, 1, 4, 1, 5, 9, 2, 6))
    assert list(skl) == [1, 1, 2, 3, 4, 5, 6, 9]
    assert skl._offset == 0
    skl._check()

def test_init_with_string():
    """Test initialization with a string as iterable (iterates over characters)."""
    skl = SortedKeyList('dcba')
    assert list(skl) == ['a', 'b', 'c', 'd']
    assert skl._offset == 0
    skl._check()

def test_init_large_iterable():
    """Test initialization with a large iterable."""
    skl = SortedKeyList(range(1000))
    assert len(skl) == 1000
    assert skl._offset == 0
    assert list(skl) == list(range(1000))
    skl._check()

def test_init_key_with_lambda():
    """Test initialization with a lambda as key function."""
    skl = SortedKeyList([3, 1, 2], key=lambda x: x * 2)
    assert list(skl) == [1, 2, 3]
    assert skl._offset == 0
    assert skl.key is not None
    skl._check()

def test_init_key_with_constant_function():
    """Test initialization with a key function that returns constant."""

    def constant_key(x):
        return 0
    skl = SortedKeyList([3, 1, 2, 3, 1], key=constant_key)
    assert list(skl) == [3, 1, 2, 3, 1]
    assert skl._offset == 0
    skl._check()

def test_init_offset_after_empty_and_update():
    """Test that _offset is 0 after initialization, even with empty."""
    skl = SortedKeyList()
    assert skl._offset == 0
    assert skl._len == 0
    assert skl._lists == []
    assert skl._keys == []
    assert skl._maxes == []
    assert skl._index == []
    skl._check()
