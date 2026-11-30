"""Test SortedDict popitem default index."""

from sortedcontainers import SortedDict


def test_popitem_default_index():
    """popitem() should remove last item (index=-1), not first (index=0)."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    result = sd.popitem()
    assert result == ('c', 3), f"Expected ('c', 3), got {result}"


def test_popitem_index_0():
    """popitem(0) should remove first item."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    result = sd.popitem(0)
    assert result == ('a', 1), f"Expected ('a', 1), got {result}"


def test_popitem_index_1():
    """popitem(1) should remove second item."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    result = sd.popitem(1)
    assert result == ('b', 2), f"Expected ('b', 2), got {result}"


def test_popitem_negative_index():
    """popitem(-1) should remove last item."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    result = sd.popitem(-1)
    assert result == ('c', 3), f"Expected ('c', 3), got {result}"


def test_popitem_empty_dict():
    """popitem() on empty dict should raise KeyError."""
    sd = SortedDict()
    try:
        sd.popitem()
        assert False, "Expected KeyError"
    except KeyError:
        pass


def test_popitem_out_of_range():
    """popitem(100) should raise IndexError."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    try:
        sd.popitem(100)
        assert False, "Expected IndexError"
    except IndexError:
        pass


def test_popitem_default_is_negative_one():
    """popitem() without arguments should use index=-1."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    # The default should be -1, meaning last item
    result = sd.popitem()
    assert result == ('c', 3), f"Expected ('c', 3) with default index=-1, got {result}"
