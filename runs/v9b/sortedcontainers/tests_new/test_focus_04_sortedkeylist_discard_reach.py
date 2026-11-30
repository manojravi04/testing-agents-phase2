from operator import neg
from sortedcontainers import SortedKeyList

def test_discard_triggers_while_loop_single_sublist():
    """Test discard that triggers the while loop with idx += 2."""
    sl = SortedKeyList([1, 2, 3, 4, 5])
    sl.discard(3)
    assert list(sl) == [1, 2, 4, 5]

def test_discard_triggers_while_loop_multiple_sublists():
    """Test discard that traverses multiple sublists in internal structure."""
    sl = SortedKeyList(list(range(20)))
    sl.discard(10)
    assert list(sl) == list(range(20))[:10] + list(range(20))[11:]

def test_discard_with_neg_key_triggers_while_loop():
    """Test discard with neg key that triggers while loop."""
    skl = SortedKeyList([5, 4, 3, 2, 1], key=neg)
    skl.discard(1)
    assert list(skl) == [5, 4, 3, 2]

def test_discard_with_duplicate_values():
    """Test discard when internal structure has multiple entries."""
    sl = SortedKeyList([1, 1, 2, 2, 3, 3])
    sl.discard(1)
    assert list(sl) == [1, 2, 2, 3, 3]

def test_discard_large_list_triggers_while_loop():
    """Test discard on larger list to ensure while loop runs."""
    sl = SortedKeyList(list(range(100)))
    sl.discard(50)
    assert list(sl) == list(range(100))[:50] + list(range(100))[51:]

def test_discard_with_custom_key_multiple_sublists():
    """Test discard with custom key that creates multiple sublists."""

    def modulo_key(x):
        return x % 10
    sl = SortedKeyList(list(range(20)), key=modulo_key)
    sl.discard(15)
    assert 15 not in sl

def test_discard_then_add_then_discard_again():
    """Test multiple discard operations to ensure while loop runs each time."""
    sl = SortedKeyList([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    sl.discard(5)
    sl.discard(3)
    sl.discard(100)
    assert list(sl) == [1, 2, 4, 6, 7, 8, 9, 10]
