"""Test SortedDict peekitem default index."""

from sortedcontainers import SortedDict


def test_peekitem_default_index():
    """peekitem() should return last item (index=-1), not first (index=-2)."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    result = sd.peekitem()
    assert result == ('c', 3), f"Expected ('c', 3) with default index=-1, got {result}"


def test_peekitem_index_0():
    """peekitem(0) should return first item."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    result = sd.peekitem(0)
    assert result == ('a', 1), f"Expected ('a', 1), got {result}"


def test_peekitem_index_1():
    """peekitem(1) should return second item."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    result = sd.peekitem(1)
    assert result == ('b', 2), f"Expected ('b', 2), got {result}"


def test_peekitem_negative_index():
    """peekitem(-1) should return last item."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    result = sd.peekitem(-1)
    assert result == ('c', 3), f"Expected ('c', 3), got {result}"


def test_peekitem_empty_dict():
    """peekitem() on empty dict should raise IndexError."""
    sd = SortedDict()
    try:
        sd.peekitem()
        assert False, "Expected IndexError"
    except IndexError:
        pass


def test_peekitem_out_of_range():
    """peekitem(100) should raise IndexError."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    try:
        sd.peekitem(100)
        assert False, "Expected IndexError"
    except IndexError:
        pass


def test_peekitem_default_is_negative_one():
    """peekitem() without arguments should use index=-1."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    # The default should be -1, meaning last item
    result = sd.peekitem()
    assert result == ('c', 3), f"Expected ('c', 3) with default index=-1, got {result}"
