from sortedcontainers import SortedKeyList

def test_discard_last_sublist_value():
    """Test discarding a value from the last sublist."""
    skl = SortedKeyList(range(100))
    assert len(skl) == 100
    skl.discard(99)
    assert len(skl) == 99
    assert 99 not in skl
    assert list(skl) == list(range(99))

def test_discard_with_string_key_function():
    """Test discarding with a string key function that causes grouping."""
    skl = SortedKeyList(['apple', 'banana', 'cherry', 'date', 'elderberry'], key=str.lower)
    assert len(skl) == 5
    skl.discard('banana')
    assert len(skl) == 4
    assert 'banana' not in skl
    assert 'apple' in skl
    assert 'cherry' in skl

def test_discard_multiple_times_same_value():
    """Test discarding the same value multiple times (should be idempotent)."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    assert len(skl) == 5
    skl.discard(3)
    assert len(skl) == 4
    assert 3 not in skl
    skl.discard(3)
    assert len(skl) == 4
    assert 3 not in skl
    skl.discard(3)
    assert len(skl) == 4

def test_discard_with_negative_values():
    """Test discarding negative values."""
    skl = SortedKeyList([-5, -3, -1, 0, 2, 4])
    assert len(skl) == 6
    skl.discard(-3)
    assert len(skl) == 5
    assert -3 not in skl
    assert list(skl) == [-5, -1, 0, 2, 4]

def test_discard_with_large_key_values():
    """Test discarding values with large key values."""
    skl = SortedKeyList([1000000, 2000000, 3000000, 4000000, 5000000])
    assert len(skl) == 5
    skl.discard(3000000)
    assert len(skl) == 4
    assert 3000000 not in skl
    assert list(skl) == [1000000, 2000000, 4000000, 5000000]
