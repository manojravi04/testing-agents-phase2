"""Tests for cachedmethod decorator"""
from cachetools import cachedmethod, LRUCache, keys
























class TestCachedMethodHashKey:
    """Test with hashkey from cachetools.keys"""

    def test_with_hashkey(self):
        """Should work with hashkey as key function"""
        cache = LRUCache(maxsize=10)
        
        @cachedmethod(lambda self: cache, key=keys.hashkey('pep'))
        def get_pep(self, num):
            return f"PEP #{num}"
        
        obj = object()
        result = get_pep(obj, 1)
        assert result == "PEP #1"


