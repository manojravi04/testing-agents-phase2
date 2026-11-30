import pytest
from sortedcontainers import SortedKeyList

def test_discard_with_key_function_multiple_sublists():
    """Test discard traverses multiple sublists to reach idx += 2 line."""
    skl = SortedKeyList(['a', 'A', 'b', 'B', 'c', 'C'], key=str.upper)
    skl.discard('a')
    assert len(skl) == 5
    assert 'a' not in skl
    assert 'A' in skl

def test_discard_reaches_boundary_condition():
    """Test discard reaches the idx == len_sublist boundary check."""
    from operator import itemgetter
    skl = SortedKeyList([(1, 'a'), (2, 'a'), (3, 'b'), (4, 'b')], key=itemgetter(1))
    skl.discard((1, 'a'))
    assert len(skl) == 3
    assert (1, 'a') not in skl
    assert (2, 'a') in skl

def test_discard_reaches_boundary_with_key_function():
    """Test discard reaches idx += 2 with neg key function."""
    from operator import neg
    skl = SortedKeyList([5, 4, 3, 2, 1], key=neg)
    skl.discard(2)
    assert len(skl) == 4
    assert 2 not in skl
    assert skl == [5, 4, 3, 1]

def test_discard_traverses_all_sublists():
    """Test discard traverses through all sublists in a multi-sublist structure."""
    skl = SortedKeyList([1, 1, 2, 2, 3, 3], key=lambda x: x)
    skl.discard(1)
    assert len(skl) == 5
    assert 1 in skl
    assert skl == [1, 2, 2, 3, 3]

def test_discard_with_empty_result_after_traversal():
    """Test discard that traverses and results in empty list."""
    skl = SortedKeyList([42], key=lambda x: x)
    skl.discard(42)
    assert len(skl) == 0
    assert skl == []

def test_discard_key_match_value_mismatch_traverses():
    """Test discard where key matches but value doesn't, forcing traversal."""
    skl = SortedKeyList([(1, 'first'), (2, 'first'), (3, 'second')], key=lambda x: x[1])
    skl.discard((1, 'first'))
    assert len(skl) == 2
    assert (1, 'first') not in skl
    assert (2, 'first') in skl
    assert (3, 'second') in skl
