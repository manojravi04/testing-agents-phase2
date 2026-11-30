from operator import neg, itemgetter
from sortedcontainers import SortedKeyList, SortedList

def test_discard_single_element():
    """Test discard on a single element list."""
    sl = SortedKeyList([1])
    sl.discard(1)
    assert list(sl) == []

def test_discard_nonexistent():
    """Test discard when value is not in list (should do nothing)."""
    sl = SortedKeyList([1, 2, 3])
    sl.discard(5)
    assert list(sl) == [1, 2, 3]

def test_discard_with_key_function():
    """Test discard with a key function (from docstring example)."""
    skl = SortedKeyList([5, 4, 3, 2, 1], key=neg)
    skl.discard(1)
    assert list(skl) == [5, 4, 3, 2]

def test_discard_multiple_times():
    """Test discard multiple times, including non-existent values."""
    sl = SortedKeyList([1, 2, 3, 4, 5])
    sl.discard(3)
    sl.discard(1)
    sl.discard(10)
    sl.discard(4)
    assert list(sl) == [2, 5]

def test_discard_with_identity_key():
    """Test discard with identity key function (default)."""
    sl = SortedKeyList([10, 20, 30, 40])
    sl.discard(20)
    assert list(sl) == [10, 30, 40]

def test_discard_empty_list():
    """Test discard on empty list."""
    sl = SortedKeyList()
    sl.discard(1)
    assert list(sl) == []

def test_discard_from_docstring():
    """Test the exact example from the docstring."""
    skl = SortedKeyList([5, 4, 3, 2, 1], key=neg)
    skl.discard(1)
    skl.discard(0)
    assert skl == [5, 4, 3, 2]

def test_discard_doubled_values():
    """Test discard when values would cause idx to wrap around."""
    sl = SortedKeyList(list(range(100)))
    sl.discard(50)
    assert 50 not in sl
    assert list(sl) == list(range(100))[:50] + list(range(100))[51:]

def test_discard_with_large_list():
    """Test discard on a larger list to exercise the while loop."""
    sl = SortedKeyList(range(1000))
    sl.discard(500)
    assert 500 not in sl
    assert list(sl) == list(range(1000))[:500] + list(range(1000))[501:]

def test_discard_preserves_order():
    """Test that discard maintains sorted order."""
    sl = SortedKeyList([3, 1, 4, 1, 5, 9, 2, 6])
    sl.discard(1)
    sl.discard(1)
    assert list(sl) == [2, 3, 4, 5, 6, 9]
