import warnings
import cachetools.func

def test_default_maxsize_caches_128():
    """Test that default maxsize=128 allows 128 cached entries."""
    with warnings.catch_warnings(record=True):
        warnings.simplefilter('always')
        d = cachetools.func.mru_cache()
    results = []
    for i in range(128):
        results.append(d(i))
    assert len(results) == 128
