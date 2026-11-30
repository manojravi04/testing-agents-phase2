from sortedcontainers import SortedKeyList
from operator import neg

def test_update_empty_list():
    """Test update on an empty SortedKeyList."""
    skl = SortedKeyList()
    skl.update([3, 1, 2])
    assert list(skl) == [1, 2, 3]

def test_update_with_key_function():
    """Test that update maintains correct order with custom key."""
    skl = SortedKeyList(key=neg)
    skl.update([3, 1, 2])
    assert list(skl) == [3, 2, 1]
    assert skl.key == neg

def test_update_multiple_times():
    """Test multiple updates maintain correct order."""
    skl = SortedKeyList(key=neg)
    skl.update([3, 1, 2])
    assert list(skl) == [3, 2, 1]
    skl.update([5, 4])
    assert list(skl) == [5, 4, 3, 2, 1]
    skl.update([0])
    assert list(skl) == [5, 4, 3, 2, 1, 0]

def test_update_with_duplicates():
    """Test update handles duplicate values correctly."""
    skl = SortedKeyList()
    skl.update([1, 2, 1, 3])
    assert len(skl) == 4
    assert list(skl) == [1, 1, 2, 3]

def test_update_large_iterable():
    """Test update with larger iterable that may trigger rebuild."""
    skl = SortedKeyList(range(10))
    skl.update([100, 50, 75])
    expected = sorted([*range(10), 100, 50, 75])
    assert list(skl) == expected
    assert len(skl) == 13

def test_update_with_negative_values():
    """Test update with negative values and key function."""
    skl = SortedKeyList(key=neg)
    skl.update([-1, -3, -2])
    assert list(skl) == [-1, -2, -3]

def test_update_single_value():
    """Test update with exactly one value."""
    skl = SortedKeyList()
    skl.update([42])
    assert len(skl) == 1
    assert list(skl) == [42]
