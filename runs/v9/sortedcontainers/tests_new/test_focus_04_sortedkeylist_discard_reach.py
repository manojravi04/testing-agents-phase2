from operator import neg
from sortedcontainers import SortedKeyList

def test_discard_with_duplicate_keys_in_multiple_sublists():
    """Test discard when key exists in multiple sublists - reaches while loop."""
    skl = SortedKeyList([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    for i in range(11, 21):
        skl.add(i)
    skl.discard(5)
    assert len(skl) == 19
    assert 5 not in skl
    assert list(skl) == list(range(1, 5)) + list(range(6, 21))

def test_discard_nonexistent_key_traverses_all_sublists():
    """Test that discard traverses all sublists when key not found."""
    skl = SortedKeyList(list(range(100)))
    skl.discard(999)
    assert len(skl) == 100
    assert 999 not in skl
    assert list(skl) == list(range(100))

def test_discard_with_neg_key_function():
    """Test discard with neg key function - from documentation example."""
    from operator import neg
    skl = SortedKeyList([5, 4, 3, 2, 1], key=neg)
    assert len(skl) == 5
    assert list(skl) == [5, 4, 3, 2, 1]
    skl.discard(1)
    assert len(skl) == 4
    assert 1 not in skl
    assert list(skl) == [5, 4, 3, 2]
    skl.discard(3)
    assert len(skl) == 3
    assert list(skl) == [5, 4, 2]

def test_discard_middle_value_with_multiple_sublists():
    """Test discard of middle value when multiple sublists exist."""
    skl = SortedKeyList(list(range(100)))
    target = 50
    skl.discard(target)
    assert len(skl) == 99
    assert target not in skl
    remaining = list(skl)
    assert len(remaining) == 99
    assert remaining.count(target) == 0
    assert remaining[0] == 0
    assert remaining[49] == 49
    assert remaining[50] == 51
    assert remaining[98] == 99

def test_discard_last_value_with_multiple_sublists():
    """Test discard of last value when multiple sublists exist."""
    skl = SortedKeyList(list(range(100)))
    target = 99
    skl.discard(target)
    assert len(skl) == 99
    assert target not in skl
    remaining = list(skl)
    assert len(remaining) == 99
    assert remaining[-1] == 98

def test_discard_first_value_with_multiple_sublists():
    """Test discard of first value when multiple sublists exist."""
    skl = SortedKeyList(list(range(100)))
    target = 0
    skl.discard(target)
    assert len(skl) == 99
    assert target not in skl
    remaining = list(skl)
    assert len(remaining) == 99
    assert remaining[0] == 1

def test_discard_empty_then_nonempty():
    """Test discard on empty list then non-empty."""
    skl = SortedKeyList()
    assert len(skl) == 0
    assert skl._maxes == []
    skl.discard(1)
    assert len(skl) == 0
    skl.add(1)
    skl.add(2)
    skl.add(3)
    assert len(skl) == 3
    skl.discard(2)
    assert len(skl) == 2
    assert list(skl) == [1, 3]
