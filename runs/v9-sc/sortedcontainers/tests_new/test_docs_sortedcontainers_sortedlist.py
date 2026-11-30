"""Examples from the docstrings of sortedcontainers.sortedlist."""

import pytest






def test_doc_sortedlist_SortedList___delitem():
    from sortedcontainers.sortedlist import SortedList
    sl = SortedList('abcde')
    del sl[2]
    assert repr(sl) == "SortedList(['a', 'b', 'd', 'e'])"
    del sl[:2]
    assert repr(sl) == "SortedList(['d', 'e'])"








def test_doc_sortedlist_SortedList___contains():
    from sortedcontainers.sortedlist import SortedList
    sl = SortedList([1, 2, 3, 4, 5])
    assert repr(3 in sl) == 'True'

def test_doc_sortedlist_SortedList_discard():
    from sortedcontainers.sortedlist import SortedList
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(5)
    sl.discard(0)
    assert repr(sl == [1, 2, 3, 4]) == 'True'






















