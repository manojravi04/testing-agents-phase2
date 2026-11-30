"""Examples from the docstrings of sortedcontainers.sortedset."""

import pytest






def test_doc_sortedset_SortedSet___contains():
    from sortedcontainers.sortedset import SortedSet
    ss = SortedSet([1, 2, 3, 4, 5])
    assert repr(3 in ss) == 'True'











