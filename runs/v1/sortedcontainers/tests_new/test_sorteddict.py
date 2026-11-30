# -*- coding: utf-8 -*-

from .context import sortedcontainers
from sortedcontainers import SortedDict
import pytest

def test_init_with_dict():
    """Test that SortedDict can be initialized with a regular dict."""
    d = {'alpha': 1, 'beta': 2}
    sd = SortedDict(d)
    assert sd == d
    assert list(sd.keys()) == ['alpha', 'beta']

def test_init_with_list_of_tuples():
    """Test that SortedDict can be initialized with a list of tuples."""
    sd = SortedDict([('alpha', 1), ('beta', 2)])
    assert sd == {'alpha': 1, 'beta': 2}
    assert list(sd.keys()) == ['alpha', 'beta']

def test_init_with_keyword_args():
    """Test that SortedDict can be initialized with keyword arguments."""
    sd = SortedDict(alpha=1, beta=2)
    assert sd == {'alpha': 1, 'beta': 2}
    assert list(sd.keys()) == ['alpha', 'beta']

def test_init_with_key_function():
    """Test that SortedDict can be initialized with a key function."""
    sd = SortedDict(key=str.lower)
    sd['A'] = 1
    sd['a'] = 2
    # With key=str.lower, 'A' and 'a' should be treated as the same key
    # The last value should be stored
    assert sd['A'] == 2
    assert len(sd) == 1

def test_setdefault():
    """Test that setdefault adds a new key-value pair."""
    sd = SortedDict()
    sd.setdefault('alpha', 1)
    assert sd['alpha'] == 1
    assert list(sd.keys()) == ['alpha']

def test_setdefault_existing_key():
    """Test that setdefault does not update existing key."""
    sd = SortedDict({'alpha': 1})
    sd.setdefault('alpha', 2)
    assert sd['alpha'] == 1

def test_update():
    """Test that update adds multiple key-value pairs."""
    sd = SortedDict()
    sd.update([('alpha', 1), ('beta', 2)])
    assert list(sd.keys()) == ['alpha', 'beta']
    assert sd['alpha'] == 1
    assert sd['beta'] == 2

def test_update_existing_keys():
    """Test that update overwrites existing keys."""
    sd = SortedDict({'alpha': 1})
    sd.update({'alpha': 2})
    assert sd['alpha'] == 2

def test_popitem():
    """Test that popitem removes and returns the last item in sorted order."""
    sd = SortedDict({'alpha': 1, 'beta': 2, 'gamma': 3})
    key, value = sd.popitem()
    assert key == 'gamma'
    assert value == 3
    assert list(sd.keys()) == ['alpha', 'beta']

def test_popitem_first():
    """Test that popitem can remove the first item."""
    sd = SortedDict({'alpha': 1, 'beta': 2, 'gamma': 3})
    key, value = sd.popitem(index=0)
    assert key == 'alpha'
    assert value == 1
    assert list(sd.keys()) == ['beta', 'gamma']

def test_popitem_empty():
    """Test that popitem on empty dict raises KeyError."""
    sd = SortedDict()
    with pytest.raises(KeyError):
        sd.popitem()

def test_contains():
    """Test that __contains__ works correctly."""
    sd = SortedDict({'alpha': 1, 'beta': 2})
    assert 'alpha' in sd
    assert 'gamma' not in sd

def test_get():
    """Test that get returns the value for a key."""
    sd = SortedDict({'alpha': 1})
    assert sd.get('alpha') == 1
    assert sd.get('gamma') is None

def test_get_with_default():
    """Test that get returns the default value for missing key."""
    sd = SortedDict({'alpha': 1})
    assert sd.get('gamma', 'default') == 'default'

def test_keys_view():
    """Test that keys returns a sorted view."""
    sd = SortedDict({'beta': 2, 'alpha': 1, 'gamma': 3})
    keys = list(sd.keys())
    assert keys == ['alpha', 'beta', 'gamma']

def test_items_view():
    """Test that items returns a sorted view of key-value pairs."""
    sd = SortedDict({'beta': 2, 'alpha': 1, 'gamma': 3})
    items = list(sd.items())
    assert items == [('alpha', 1), ('beta', 2), ('gamma', 3)]

def test_values_view():
    """Test that values returns a view of values."""
    sd = SortedDict({'alpha': 1, 'beta': 2, 'gamma': 3})
    values = list(sd.values())
    assert values == [1, 2, 3]

def test_copy():
    """Test that copy creates a shallow copy."""
    sd = SortedDict({'alpha': 1, 'beta': 2})
    sd_copy = sd.copy()
    assert sd == sd_copy
    sd['alpha'] = 100
    assert sd['alpha'] == 100
    assert sd_copy['alpha'] == 1

def test_fromkeys():
    """Test that fromkeys creates a new sorted dict with specified values."""
    sd = SortedDict.fromkeys(['alpha', 'beta', 'gamma'], 1)
    assert list(sd.keys()) == ['alpha', 'beta', 'gamma']
    assert all(v == 1 for v in sd.values())

def test_reversed():
    """Test that __reversed__ returns items in reverse sorted order."""
    sd = SortedDict({'alpha': 1, 'beta': 2, 'gamma': 3})
    reversed_items = list(reversed(sd.items()))
    assert reversed_items == [('gamma', 3), ('beta', 2), ('alpha', 1)]

def test_eq():
    """Test that == compares equality correctly."""
    sd1 = SortedDict({'alpha': 1, 'beta': 2})
    sd2 = SortedDict({'alpha': 1, 'beta': 2})
    assert sd1 == sd2

def test_ne():
    """Test that != compares inequality correctly."""
    sd1 = SortedDict({'alpha': 1, 'beta': 2})
    sd2 = SortedDict({'alpha': 1, 'beta': 3})
    assert sd1 != sd2

def test_iter():
    """Test that iteration returns items in sorted order."""
    sd = SortedDict({'beta': 2, 'alpha': 1, 'gamma': 3})
    items = list(sd)
    assert items == [('alpha', 1), ('beta', 2), ('gamma', 3)]
