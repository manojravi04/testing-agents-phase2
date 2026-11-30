import pytest
import cachetools


def test_repr_empty_cache():
    """Empty cache should show currsize=0."""
    # Empty cache: no items, currsize should be 0
    c = cachetools.Cache(maxsize=10)
    assert repr(c) == "Cache({}, maxsize=10, currsize=0)"


def test_repr_single_item():
    """Cache with one item should show currsize=1."""
    # One item added: currsize should be 1
    c = cachetools.Cache(maxsize=10)
    c['key'] = 'value'
    assert repr(c) == "Cache({'key': 'value'}, maxsize=10, currsize=1)"


def test_repr_multiple_items():
    """Cache with multiple items should show correct currsize."""
    # Three items added: currsize should be 3
    c = cachetools.Cache(maxsize=10)
    c['a'] = 1
    c['b'] = 2
    c['c'] = 3
    assert repr(c) == "Cache({'a': 1, 'b': 2, 'c': 3}, maxsize=10, currsize=3)"


def test_repr_at_maxsize():
    """Cache at exactly maxsize should show correct currsize."""
    # maxsize=3, three items: currsize should be 3
    c = cachetools.Cache(maxsize=3)
    c['a'] = 1
    c['b'] = 2
    c['c'] = 3
    assert repr(c) == "Cache({'a': 1, 'b': 2, 'c': 3}, maxsize=3, currsize=3)"


def test_repr_past_maxsize_eviction():
    """Cache past maxsize should have evicted items and show correct currsize."""
    # maxsize=2, add 3 items: one should be evicted, currsize=2
    c = cachetools.Cache(maxsize=2)
    c['a'] = 1
    c['b'] = 2
    c['c'] = 3  # 'a' should be evicted
    assert repr(c) == "Cache({'b': 2, 'c': 3}, maxsize=2, currsize=2)"


def test_repr_maxsize_zero():
    """Cache with maxsize=0 should not accept items."""
    # maxsize=0 means no items allowed
    c = cachetools.Cache(maxsize=0)
    assert repr(c) == "Cache({}, maxsize=0, currsize=0)"


def test_repr_maxsize_one():
    """Cache with maxsize=1 should hold exactly one item."""
    # maxsize=1, one item: currsize should be 1
    c = cachetools.Cache(maxsize=1)
    c['key'] = 'value'
    assert repr(c) == "Cache({'key': 'value'}, maxsize=1, currsize=1)"


def test_repr_maxsize_two_items():
    """Cache with maxsize=2 and two items should show currsize=2."""
    # maxsize=2, two items: currsize should be 2
    c = cachetools.Cache(maxsize=2)
    c['x'] = 10
    c['y'] = 20
    assert repr(c) == "Cache({'x': 10, 'y': 20}, maxsize=2, currsize=2)"