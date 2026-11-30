from sortedcontainers import SortedKeyList
from operator import itemgetter

def test_delete_with_index_update():
    """Test that index is properly decremented after deletion."""
    sl = SortedKeyList(key=itemgetter(0))
    sl._reset(100)
    for i in range(100):
        sl.add((i, f'val{i}'))
    sl._delete(0, 50)
    sl._check()
    assert sl._len == 99
    sl._check()

def test_delete_with_child_index_boundary():
    """Test deletion when child index is 0 (root node)."""
    sl = SortedKeyList(key=itemgetter(0))
    sl._reset(100)
    for i in range(150):
        sl.add((i, f'val{i}'))
    sl._delete(0, 0)
    assert sl._len == 149
    sl._check()
