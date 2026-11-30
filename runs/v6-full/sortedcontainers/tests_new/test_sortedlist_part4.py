# Plan:
# line 1187: reached by bisect_left on empty list; documented result: 0 (like bisect module)

from sortedcontainers.sortedlist import SortedList


def test_bisect_left_empty():
    """bisect_left on empty list should return 0, like bisect module.
    
    >>> from bisect import bisect_left
    >>> bisect_left([], 1)
    0
    """
    sl = SortedList()
    assert sl.bisect_left(1) == 0


def test_bisect_left_empty_returns_zero():
    """bisect_left on empty list returns 0.
    
    >>> from bisect import bisect_left
    >>> bisect_left([], 100)
    0
    """
    sl = SortedList()
    assert sl.bisect_left(100) == 0


def test_bisect_left_empty_returns_zero_negative():
    """bisect_left on empty list returns 0 for negative value.
    
    >>> from bisect import bisect_left
    >>> bisect_left([], -5)
    0
    """
    sl = SortedList()
    assert sl.bisect_left(-5) == 0


def test_bisect_left_empty_returns_zero_float():
    """bisect_left on empty list returns 0 for float value.
    
    >>> from bisect import bisect_left
    >>> bisect_left([], 3.14)
    0
    """
    sl = SortedList()
    assert sl.bisect_left(3.14) == 0


def test_bisect_left_empty_returns_zero_string():
    """bisect_left on empty list returns 0 for string value.
    
    >>> from bisect import bisect_left
    >>> bisect_left([], 'z')
    0
    """
    sl = SortedList()
    assert sl.bisect_left('z') == 0


def test_bisect_left_empty_returns_zero_none():
    """bisect_left on empty list returns 0 for None value.
    
    >>> from bisect import bisect_left
    >>> bisect_left([], None)
    0
    """
    sl = SortedList()
    assert sl.bisect_left(None) == 0


def test_bisect_left_empty_returns_zero_zero():
    """bisect_left on empty list returns 0 for 0 value.
    
    >>> from bisect import bisect_left
    >>> bisect_left([], 0)
    0
    """
    sl = SortedList()
    assert sl.bisect_left(0) == 0


def test_bisect_left_empty_returns_zero_large():
    """bisect_left on empty list returns 0 for large value.
    
    >>> from bisect import bisect_left
    >>> bisect_left([], 10**100)
    0
    """
    sl = SortedList()
    assert sl.bisect_left(10**100) == 0










