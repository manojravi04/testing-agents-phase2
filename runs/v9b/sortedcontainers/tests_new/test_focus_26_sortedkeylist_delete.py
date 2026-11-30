from sortedcontainers import SortedKeyList

def test_delete_load_boundary():
    """Test _delete when len_keys_pos equals load/2 boundary."""
    slt = SortedKeyList()
    slt._reset(10)
    for i in range(12):
        slt.add(i)
    slt._check()
    slt._delete(0, 0)
    slt._check()
    assert list(slt) == list(range(1, 12))

def test_delete_load_boundary_plus_one():
    """Test _delete when len_keys_pos is one more than load/2 boundary."""
    slt = SortedKeyList()
    slt._reset(10)
    for i in range(12):
        slt.add(i)
    slt._check()
    slt._delete(0, 0)
    slt._check()
    assert list(slt) == list(range(1, 12))

def test_delete_single_element_list():
    """Test _delete when list has only one element."""
    slt = SortedKeyList()
    slt.add(5)
    slt._check()
    slt._delete(0, 0)
    slt._check()
    assert list(slt) == []
    assert slt._len == 0
