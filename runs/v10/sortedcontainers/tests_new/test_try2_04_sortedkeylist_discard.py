import pytest
from sortedcontainers import SortedKeyList
from operator import neg, itemgetter

def test_discard_with_duplicates_and_key():
    """Test discard when there are duplicate values with different keys."""

    def key_func(x):
        return x * 2
    skl = SortedKeyList([5, 5, 5], key=key_func)
    skl.discard(5)
    assert len(skl) == 2
    assert 5 in skl
    skl.discard(5)
    assert len(skl) == 1
    assert 5 in skl
    skl.discard(5)
    assert len(skl) == 0
    assert 5 not in skl

def test_discard_with_key_function_negative_values():
    """Test discard with key function and negative values."""
    skl = SortedKeyList([-5, -3, -1, 0, 2, 4], key=neg)
    skl.discard(-3)
    assert -3 not in skl
    assert len(skl) == 5
    skl.discard(0)
    assert 0 not in skl
    assert len(skl) == 4
    skl.discard(4)
    assert 4 not in skl
    assert len(skl) == 3

def test_discard_key_function_with_string_values():
    """Test discard with key function and string values."""

    def key_func(s):
        return len(s)
    skl = SortedKeyList(['a', 'ab', 'abc', 'abcd', 'abcde'], key=key_func)
    skl.discard('abc')
    assert 'abc' not in skl
    assert len(skl) == 4
    skl.discard('a')
    assert 'a' not in skl
    assert len(skl) == 3
    skl.discard('abcde')
    assert 'abcde' not in skl
    assert len(skl) == 2

def test_discard_key_function_complex_key():
    """Test discard with a complex key function."""

    def key_func(x):
        return (x // 2, x % 2)
    skl = SortedKeyList([0, 1, 2, 3, 4, 5, 6, 7, 8, 9], key=key_func)
    skl.discard(1)
    assert 1 not in skl
    assert len(skl) == 9
    skl.discard(3)
    assert 3 not in skl
    assert len(skl) == 8
    skl.discard(5)
    assert 5 not in skl
    assert len(skl) == 7

def test_discard_key_function_boundary_values():
    """Test discard at boundary values with key function."""

    def key_func(x):
        return x
    skl = SortedKeyList([-1000000, -100, -1, 0, 1, 100, 1000000])
    skl.discard(-1000000)
    assert -1000000 not in skl
    assert len(skl) == 6
    skl.discard(1000000)
    assert 1000000 not in skl
    assert len(skl) == 5
    skl.discard(0)
    assert 0 not in skl
    assert len(skl) == 4
