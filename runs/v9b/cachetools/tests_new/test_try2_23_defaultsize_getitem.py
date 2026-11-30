import pytest
from cachetools import _DefaultSize


def test_default_size_getitem_with_none_key():
    """Test __getitem__ with None key returns 1."""
    ds = _DefaultSize()
    assert ds[None] == 1


def test_default_size_getitem_with_boolean_key():
    """Test __getitem__ with boolean keys returns 1."""
    ds = _DefaultSize()
    assert ds[True] == 1
    assert ds[False] == 1


def test_default_size_getitem_with_list_key():
    """Test __getitem__ with list key returns 1."""
    ds = _DefaultSize()
    assert ds[[1, 2, 3]] == 1


def test_default_size_getitem_with_tuple_key():
    """Test __getitem__ with tuple key returns 1."""
    ds = _DefaultSize()
    assert ds[(1, 2, 3)] == 1


def test_default_size_getitem_with_none_value():
    """Test __getitem__ with None as value returns 1."""
    ds = _DefaultSize()
    assert ds[None] == 1


def test_default_size_getitem_with_zero():
    """Test __getitem__ with 0 returns 1."""
    ds = _DefaultSize()
    assert ds[0] == 1


def test_default_size_getitem_with_one():
    """Test __getitem__ with 1 returns 1."""
    ds = _DefaultSize()
    assert ds[1] == 1


def test_default_size_getitem_with_two():
    """Test __getitem__ with 2 returns 1."""
    ds = _DefaultSize()
    assert ds[2] == 1


def test_default_size_getitem_consistency_across_many_keys():
    """Test __getitem__ returns 1 consistently across many different keys."""
    ds = _DefaultSize()
    keys = [
        None, 1, 2, 3, 4, 5, 6, 7, 8, 9,
        "a", "b", "c", "d", "e",
        True, False,
        [], (), {}, set(),
        0.0, 0.1, 0.2, 0.3,
        -1, -2, -3
    ]
    for key in keys:
        assert ds[key] == 1, f"Key {key!r} should return 1"


def test_default_size_getitem_multiple_sequential_calls():
    """Test __getitem__ returns 1 after many sequential calls."""
    ds = _DefaultSize()
    results = []
    for i in range(100):
        results.append(ds[i])
    assert all(r == 1 for r in results)
    assert len(results) == 100


def test_default_size_getitem_same_key_multiple_times():
    """Test __getitem__ returns 1 when called multiple times with same key."""
    ds = _DefaultSize()
    key = "persistent_key"
    for _ in range(50):
        assert ds[key] == 1


def test_default_size_getitem_various_numeric_types():
    """Test __getitem__ returns 1 for various numeric types."""
    ds = _DefaultSize()
    assert ds[0] == 1
    assert ds[0.0] == 1
    assert ds[0.5] == 1
    assert ds[1] == 1
    assert ds[1.5] == 1
    assert ds[2] == 1
    assert ds[-1] == 1
    assert ds[-1.5] == 1
    assert ds[100] == 1
    assert ds[100.5] == 1