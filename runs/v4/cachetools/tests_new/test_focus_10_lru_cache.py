import cachetools.func

def test_callable_maxsize_default_128():
    """Test callable maxsize with default behavior when not callable."""

    @cachetools.func.lru_cache(maxsize=10)
    def func(x):
        return x * 2
    for i in range(10):
        func(i)
    for i in range(10):
        assert func(i) == i * 2

def test_callable_maxsize_none():
    """Test callable maxsize with None - unlimited cache."""

    @cachetools.func.lru_cache(maxsize=None)
    def func(x):
        return x * 2
    func(1)
    func(2)
    func(3)
    func(4)
    func(5)
    assert func(1) == 2
    assert func(5) == 10
