from sortedcontainers import SortedKeyList

def test_expand_index_update_path_reaches_while_loop():
    """Test that _expand's index update path executes when sublist doesn't need split."""
    sl = SortedKeyList(key=lambda x: x)
    sl._reset(load=10)
    for i in range(25):
        sl.add(i)
    sl.add(26)
    sl._expand(0)
    assert sl._len == 26

def test_expand_index_update_with_multiple_sublists():
    """Test index update when multiple sublists exist."""
    sl = SortedKeyList(key=lambda x: x)
    sl._reset(load=5)
    for i in range(30):
        sl.add(i)
    assert len(sl._lists) >= 2
    sl._expand(0)
    assert sl._len == 30

def test_expand_index_update_with_zero_position():
    """Test index update when expanding at position 0."""
    sl = SortedKeyList(key=lambda x: x)
    sl._reset(load=12)
    for i in range(50):
        sl.add(i)
    sl._expand(0)
    assert sl._len == 50
    assert list(sl)[:5] == [0, 1, 2, 3, 4]

def test_expand_index_update_does_not_split_small_list():
    """Test that _expand doesn't split when sublist is small."""
    sl = SortedKeyList(key=lambda x: x)
    sl._reset(load=20)
    for i in range(35):
        sl.add(i)
    assert sl._len == 35
    assert len(sl._lists) == 1
    sl._expand(0)
    assert len(sl._lists) == 1
    assert sl._len == 35
