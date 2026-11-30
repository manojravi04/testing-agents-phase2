"""Examples from a documentation file."""

from sortedcontainers import *

def test_doc_README_1():
    from sortedcontainers import SortedList
    sl = SortedList(['e', 'a', 'c', 'd', 'b'])
    assert repr(sl) == "SortedList(['a', 'b', 'c', 'd', 'e'])"
    sl *= 10000000
    assert repr(sl.count('c')) == '10000000'
    assert repr(sl[-3:]) == "['e', 'e', 'e']"
    from sortedcontainers import SortedDict
    sd = SortedDict({'c': 3, 'a': 1, 'b': 2})
    assert repr(sd) == "SortedDict({'a': 1, 'b': 2, 'c': 3})"
    pass
    from sortedcontainers import SortedSet
    ss = SortedSet('abracadabra')
    assert repr(ss) == "SortedSet(['a', 'b', 'c', 'd', 'r'])"
    assert repr(ss.bisect_left('c')) == '2'
