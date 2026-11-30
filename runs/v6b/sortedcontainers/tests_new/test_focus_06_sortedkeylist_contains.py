from sortedcontainers import SortedKeyList

def test_contains_empty_list():
    """Test __contains__ on empty list."""
    skl = SortedKeyList()
    assert 42 not in skl

def test_contains_single_element():
    """Test __contains__ with a single element."""
    skl = SortedKeyList([10], key=lambda x: -x)
    assert 10 in skl
    assert 5 not in skl
    assert 15 not in skl

def test_contains_multiple_sublists():
    """Test __contains__ when values span multiple sublists."""
    skl = SortedKeyList([1, 2, 3, 4, 5], key=lambda x: -x)
    assert 1 in skl
    assert 2 in skl
    assert 3 in skl
    assert 4 in skl
    assert 5 in skl
    assert 0 not in skl
    assert 6 not in skl
    assert -1 not in skl

def test_contains_exact_boundary():
    """Test __contains__ at boundary of key values."""
    skl = SortedKeyList([1, 2, 3, 4, 5], key=lambda x: -x)
    assert -2 not in skl
    assert -3 not in skl
    assert -4 not in skl

def test_contains_with_modulo_key():
    """Test __contains__ with modulo key function."""

    def modulo(x):
        return x % 10
    skl = SortedKeyList([1, 11, 21, 2, 12], key=modulo)
    assert 1 in skl
    assert 2 in skl
    assert 11 in skl
    assert 12 in skl
    assert 21 in skl
    assert 0 not in skl
    assert 3 not in skl

def test_contains_after_add():
    """Test __contains__ after adding elements."""
    skl = SortedKeyList([10], key=lambda x: -x)
    assert 10 in skl
    skl.add(5)
    assert 5 in skl
    assert 10 in skl
    skl.add(15)
    assert 15 in skl
    assert 5 in skl
    assert 10 in skl
    assert 15 in skl
    assert 0 not in skl
    assert 20 not in skl
