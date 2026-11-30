from operator import neg, itemgetter
from sortedcontainers import SortedKeyList


def test_discard_empty_list():
    """Discard from empty list should do nothing."""
    sl = SortedKeyList()
    sl.discard(1)
    assert len(sl) == 0


def test_discard_nonexistent_value():
    """Discard value not in list should do nothing."""
    sl = SortedKeyList([1, 2, 3])
    sl.discard(99)
    assert list(sl) == [1, 2, 3]


def test_discard_existing_value():
    """Discard value that exists should remove it."""
    sl = SortedKeyList([1, 2, 3, 4, 5])
    sl.discard(3)
    assert list(sl) == [1, 2, 4, 5]


def test_discard_with_key_function():
    """Discard with key function should use key for comparison."""
    sl = SortedKeyList([5, 4, 3, 2, 1], key=neg)
    sl.discard(1)
    assert list(sl) == [5, 4, 3, 2]


def test_discard_multiple_times():
    """Multiple discard calls should work correctly."""
    sl = SortedKeyList([1, 2, 3, 4, 5])
    sl.discard(3)
    sl.discard(2)
    sl.discard(1)
    assert list(sl) == [4, 5]


def test_discard_then_discard_nonexistent():
    """Discard existing value then discard non-existent should work."""
    sl = SortedKeyList([1, 2, 3])
    sl.discard(2)
    sl.discard(99)
    assert list(sl) == [1, 3]


def test_discard_with_modulo_key():
    """Discard with modulo key function should work."""
    def modulo(x):
        return x % 10
    
    sl = SortedKeyList([5, 4, 3, 2, 1], key=modulo)
    sl.discard(1)
    assert list(sl) == [5, 4, 3, 2]


def test_discard_with_duplicates():
    """Discard with duplicates should remove one instance."""
    sl = SortedKeyList([1, 1, 2, 3, 3, 3])
    sl.discard(1)
    assert list(sl) == [2, 3, 3, 3]


def test_discard_after_add():
    """Discard after adding multiple values should work."""
    sl = SortedKeyList()
    sl.add(1)
    sl.add(2)
    sl.add(3)
    sl.discard(2)
    assert list(sl) == [1, 3]


def test_discard_with_large_list():
    """Discard from large list should work."""
    sl = SortedKeyList(range(1000))
    sl.discard(500)
    assert list(sl) == list(range(1000))[:500] + list(range(1000))[501:]


def test_discard_with_key_and_large_list():
    """Discard from large list with key function should work."""
    sl = SortedKeyList(range(1000), key=neg)
    sl.discard(500)
    expected = sorted(range(1000), key=neg)
    expected.remove(500)
    assert list(sl) == expected