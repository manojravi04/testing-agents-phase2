from operator import neg
from sortedcontainers import SortedKeyList

def test_update_empty_list_rebuilds():
    """Test that update on empty list triggers rebuild path."""
    skl = SortedKeyList(key=neg)
    skl.update([3, 1, 2])
    assert list(skl) == [3, 2, 1]

def test_update_small_values_no_rebuild():
    """Test that small update on non-empty list avoids rebuild."""
    skl = SortedKeyList(key=neg)
    skl.add(1)
    skl.add(2)
    skl.add(3)
    skl.add(4)
    skl.update([5])
    assert list(skl) == [5, 4, 3, 2, 1]

def test_update_values_just_below_rebuild_threshold():
    """Test update where rebuild condition is false."""
    skl = SortedKeyList(key=neg)
    skl.add(1)
    skl.add(2)
    skl.add(3)
    skl.add(4)
    skl.add(5)
    skl.update([6])
    assert list(skl) == [6, 5, 4, 3, 2, 1]

def test_update_values_just_above_rebuild_threshold():
    """Test update where rebuild condition becomes true."""
    skl = SortedKeyList(key=neg)
    skl.add(1)
    skl.add(2)
    skl.add(3)
    skl.add(4)
    skl.update([5, 6])
    assert list(skl) == [6, 5, 4, 3, 2, 1]

def test_update_multiple_small_batches():
    """Test that multiple small updates maintain order."""
    skl = SortedKeyList(key=neg)
    skl.add(10)
    skl.update([9])
    skl.update([8])
    skl.update([7])
    skl.update([6])
    assert list(skl) == [10, 9, 8, 7, 6]

def test_update_with_large_batch_triggers_rebuild():
    """Test that large batch triggers rebuild path."""
    skl = SortedKeyList(key=neg)
    skl.add(1)
    skl.add(2)
    skl.add(3)
    skl.add(4)
    skl.update(range(5, 15))
    assert list(skl) == [14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1]

def test_update_preserves_key_function_ordering():
    """Test that update respects the key function for ordering."""
    skl = SortedKeyList(key=neg)
    skl.update([10, 20, 30])
    assert list(skl) == [30, 20, 10]
