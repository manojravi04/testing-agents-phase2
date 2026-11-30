# Bug analysis for SortedKeyList.__contains__:
# line 1946: if pos != len_keys: should be == (odd one out: similar lines use ==)
# line 1945: pos += 1 should be -= (odd one out: similar lines use -=)
# line 1947: return False should be True (context suggests True is correct)
# line 1949: idx = 0 should be 1 (similar lines use 1)
# line 1943: idx -= 1 should be += (odd one out: similar lines use +=)

from sortedcontainers.sortedlist import SortedKeyList


























def test_contains_with_modulo_key():
    """Test containment with modulo key function."""
    def modulo(val):
        return val % 10
    
    skl = SortedKeyList(range(100), key=modulo)
    
    # With modulo key, values with same modulo are grouped
    assert 1 in skl
    assert 11 in skl
    assert 21 in skl
    assert 100 not in skl
