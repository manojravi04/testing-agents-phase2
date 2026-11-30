import pytest
from cachetools import LRUCache




class TestSetItem:
    """Test __setitem__ behavior."""
    
    
    
    def test_set_item_updates_order(self):
        """Setting an item moves it to end of access order."""
        cache = LRUCache(maxsize=2)
        cache['a'] = 1
        cache['b'] = 2
        cache['a'] = 10  # update 'a'
        # 'a' should be most recently used, 'b' should be evicted
        assert cache['a'] == 10
        assert 'b' not in cache












class TestMaxSize:
    """Test maxsize constraint."""
    
    def test_exceeds_maxsize_raises(self):
        """Setting a value larger than maxsize raises ValueError."""
        cache = LRUCache(maxsize=10)
        # getsizeof returns 1 by default, so value 11 is too large
        with pytest.raises(ValueError):
            cache['a'] = 11








