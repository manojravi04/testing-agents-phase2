# Bug plan:
# line 411: if _maxes: -> if not _maxes: (reached by discard on non-empty list; doc says discard removes if member)
# line 422: if _lists[pos][idx] == value: -> if _lists[pos][idx] != value: (reached by discard on existing value; doc says discard removes if member)

import pytest
from sortedcontainers.sortedlist import SortedList


class Timer:
    """Fake timer for testing."""
    def __init__(self):
        self._tick = 0
    
    def tick(self):
        self._tick += 1




def test_discard_existing_value():
    """Discard existing value should remove it (doc: 'Remove value from sorted list if it is a member')."""
    sl = SortedList([1, 2, 3])
    sl.discard(2)
    assert sl == [1, 3]




def test_discard_with_duplicates():
    """Discard should remove only one instance (doc: 'Remove value from sorted list if it is a member')."""
    sl = SortedList([1, 2, 2, 2, 3])
    sl.discard(2)
    assert sl == [1, 2, 2, 3]


def test_discard_at_beginning():
    """Discard value at beginning should work correctly."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(1)
    assert sl == [2, 3, 4, 5]


def test_discard_at_end():
    """Discard value at end should work correctly."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(5)
    assert sl == [1, 2, 3, 4]


def test_discard_with_negative_values():
    """Discard should work with negative values."""
    sl = SortedList([-5, -3, 0, 3, 5])
    sl.discard(-3)
    assert sl == [-5, 0, 3, 5]


def test_discard_with_strings():
    """Discard should work with string values."""
    sl = SortedList(['apple', 'banana', 'cherry'])
    sl.discard('banana')
    assert sl == ['apple', 'cherry']




