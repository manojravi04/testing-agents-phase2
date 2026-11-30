import pytest
from sortedcontainers import SortedDict

def test_update_threshold_boundary():
    """Test update at boundary where 10*len(pairs) == len(self)."""
    sd = SortedDict([(f'key{i}', i) for i in range(10)])
    sd.update({'newkey': 999})
    assert len(sd) == 11
    assert sd['newkey'] == 999
    assert list(sd) == [f'key{i}' for i in range(10)] + ['newkey']

def test_update_threshold_boundary_plus_one():
    """Test update just past boundary where 10*len(pairs) > len(self)."""
    sd = SortedDict([(f'key{i}', i) for i in range(10)])
    sd.update({'newkey1': 111, 'newkey2': 222})
    assert len(sd) == 12
    assert sd['newkey1'] == 111
    assert sd['newkey2'] == 222
    assert list(sd) == [f'key{i}' for i in range(10)] + ['newkey1', 'newkey2']

def test_update_overwrites_existing():
    """Test that update overwrites existing items correctly."""
    sd = SortedDict([('a', 1), ('b', 2), ('c', 3)])
    sd.update({'a': 10, 'b': 20})
    assert sd['a'] == 10
    assert sd['b'] == 20
    assert sd['c'] == 3
    assert len(sd) == 3
    assert list(sd) == ['a', 'b', 'c']
