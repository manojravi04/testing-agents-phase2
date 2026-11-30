# Tests for SortedKeyList.__contains__ bugs
# line 1945: pos += 1; reached when idx == len_sublist; documented: moves to next position
# line 1946: if pos != len_keys; reached when idx == len_sublist; documented: check if more positions exist
# line 1947: return False; reached when idx == len_sublist and pos != len_keys; documented: not found
# line 1949: idx = 0; reached when idx == len_sublist; documented: reset to start of next sublist


from operator import neg
from sortedcontainers.sortedlist import SortedKeyList












def test_contains_not_found():
    """Test that non-existent values return False."""
    skl = SortedKeyList([1, 2, 3])
    assert 0 not in skl
    assert 4 not in skl
    assert 1.5 not in skl  # non-integer
    assert "x" not in skl




def test_contains_with_complex_key():
    """Test contains with a key that produces same keys for different values."""
    # Key function that maps multiple values to same key
    def key_func(x):
        return x // 10  # Groups 0-9 to 0, 10-19 to 1, etc.
    
    skl = SortedKeyList(range(20), key=key_func)
    # Values 0-9 all have key 0, values 10-19 all have key 1
    assert 0 in skl
    assert 9 in skl
    assert 10 in skl
    assert 19 in skl
    assert 20 not in skl




