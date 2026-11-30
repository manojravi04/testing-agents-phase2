from sortedcontainers import SortedKeyList

def test_remove_multiple_occurrences_same_key_exercises_while_loop():
    """Test that removing multiple items with same key exercises the while loop."""
    skl = SortedKeyList([0, 2, 4, 1, 3], key=lambda x: x % 2)
    skl.remove(0)
    assert list(skl) == [2, 4, 1, 3]
    skl.remove(2)
    assert list(skl) == [4, 1, 3]
    skl.remove(4)
    assert list(skl) == [1, 3]

def test_remove_all_values_with_same_key_exhausts_sublists():
    """Test removing all values that share a key to exhaust the while loop."""
    skl = SortedKeyList([2, 4, 6], key=lambda x: x % 2)
    skl.remove(2)
    assert list(skl) == [4, 6]
    skl.remove(4)
    assert list(skl) == [6]
    skl.remove(6)
    assert list(skl) == []

def test_remove_from_second_sublist_exercises_pos_increment():
    """Test removing value from second sublist to exercise pos increment."""
    skl = SortedKeyList([2, 4, 1, 3], key=lambda x: x % 2)
    skl.remove(1)
    assert list(skl) == [2, 4, 3]
    skl.remove(3)
    assert list(skl) == [2, 4]

def test_remove_from_empty_sublist_scenario():
    """Test removing value when sublist becomes empty."""
    skl = SortedKeyList([10, 20, 30, 40], key=lambda x: x // 10)
    skl.remove(10)
    assert list(skl) == [20, 30, 40]
    skl.remove(20)
    assert list(skl) == [30, 40]
    skl.remove(30)
    assert list(skl) == [40]
    skl.remove(40)
    assert list(skl) == []
