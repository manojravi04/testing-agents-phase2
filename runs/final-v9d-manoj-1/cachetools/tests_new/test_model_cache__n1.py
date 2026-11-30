import random
import pytest
from cachetools import Cache, FIFOCache, LFUCache, LRUCache, MRUCache, RRCache, TTLCache, TLRUCache


class MutableModel:
    def __init__(self):
        self._data = {}
        self._order = []
    
    def __len__(self):
        return len(self._data)
    
    def __iter__(self):
        return iter(self._data)
    
    def __contains__(self, key):
        return key in self._data
    
    def __getitem__(self, key):
        return self._data[key]
    
    def __setitem__(self, key, value):
        if key in self._data:
            self._order.remove(key)
        self._data[key] = value
        self._order.append(key)
    
    def __delitem__(self, key):
        if key in self._data:
            del self._data[key]
            if key in self._order:
                self._order.remove(key)
    
    def pop(self, key, default=None):
        if key in self._data:
            value = self._data.pop(key)
            if key in self._order:
                self._order.remove(key)
            return value
        if default is not None:
            return default
        raise KeyError(key)
    
    def popitem(self):
        if self._order:
            key = self._order.pop(0)
            return key, self._data.pop(key)
    
    def get(self, key, default=None):
        return self._data.get(key, default)
    
    def setdefault(self, key, default=None):
        if key not in self._data:
            self._data[key] = default
            self._order.append(key)
        return self._data[key]
    
    def clear(self):
        self._data.clear()
        self._order.clear()


class FIFOModel(MutableModel):
    def __init__(self):
        super().__init__()
    
    def popitem(self):
        if self._order:
            key = self._order.pop(0)
            return key, self._data.pop(key)


class LRUModel(MutableModel):
    def __init__(self):
        super().__init__()
    
    def __getitem__(self, key):
        if key in self._data:
            self._order.remove(key)
            self._order.append(key)
        return self._data[key]
    
    def popitem(self):
        if self._order:
            key = self._order.pop(0)
            return key, self._data.pop(key)


class LFUModel(MutableModel):
    def __init__(self):
        super().__init__()
        self._counts = {}
    
    def __setitem__(self, key, value):
        if key in self._data:
            self._counts[key] += 1
            self._order.remove(key)
        else:
            self._counts[key] = 1
        self._data[key] = value
        self._order.append(key)
    
    def __getitem__(self, key):
        if key in self._data:
            self._counts[key] += 1
            self._order.remove(key)
            self._order.append(key)
        return self._data[key]
    
    def __delitem__(self, key):
        if key in self._data:
            del self._data[key]
            if key in self._order:
                self._order.remove(key)
            if key in self._counts:
                del self._counts[key]
    
    def popitem(self):
        if self._order:
            key = min(self._order, key=lambda k: self._counts[k])
            return key, self._data.pop(key)


class MRUModel(MutableModel):
    def __init__(self):
        super().__init__()
    
    def __getitem__(self, key):
        if key in self._data:
            self._order.remove(key)
            self._order.append(key)
        return self._data[key]
    
    def popitem(self):
        if self._order:
            key = self._order.pop()
            return key, self._data.pop(key)


class RRModel(MutableModel):
    def __init__(self):
        super().__init__()
    
    def popitem(self):
        if self._order:
            idx = random.Random(0).randint(0, len(self._order) - 1)
            key = self._order.pop(idx)
            return key, self._data.pop(key)


class TTLModel(MutableModel):
    def __init__(self):
        super().__init__()
        self._expires = {}
    
    def __setitem__(self, key, value):
        self._data[key] = value
        self._order.append(key)
        self._expires[key] = 100
    
    def __contains__(self, key):
        if key not in self._data:
            return False
        return self._expires.get(key, 0) > 0
    
    def __getitem__(self, key):
        if key in self._data and self._expires.get(key, 0) > 0:
            self._order.remove(key)
            self._order.append(key)
        return self._data[key]
    
    def __delitem__(self, key):
        if key in self._data:
            del self._data[key]
            if key in self._order:
                self._order.remove(key)
            if key in self._expires:
                del self._expires[key]
    
    def __iter__(self):
        for key in list(self._data):
            if self._expires.get(key, 0) > 0:
                yield key
    
    def __len__(self):
        return sum(1 for key in self._data if self._expires.get(key, 0) > 0)
    
    def get(self, key, default=None):
        if key in self._data and self._expires.get(key, 0) > 0:
            return self._data[key]
        return default
    
    def pop(self, key, default=None):
        if key in self._data and self._expires.get(key, 0) > 0:
            value = self._data.pop(key)
            if key in self._order:
                self._order.remove(key)
            if key in self._expires:
                del self._expires[key]
            return value
        if default is not None:
            return default
        raise KeyError(key)
    
    def clear(self):
        super().clear()
        self._expires.clear()


class TLRUModel(MutableModel):
    def __init__(self):
        super().__init__()
        self._expires = {}
    
    def __setitem__(self, key, value):
        self._data[key] = value
        self._order.append(key)
        self._expires[key] = 100
    
    def __contains__(self, key):
        if key not in self._data:
            return False
        return self._expires.get(key, 0) > 0
    
    def __getitem__(self, key):
        if key in self._data and self._expires.get(key, 0) > 0:
            self._order.remove(key)
            self._order.append(key)
        return self._data[key]
    
    def __delitem__(self, key):
        if key in self._data:
            del self._data[key]
            if key in self._order:
                self._order.remove(key)
            if key in self._expires:
                del self._expires[key]
    
    def __iter__(self):
        for key in list(self._data):
            if self._expires.get(key, 0) > 0:
                yield key
    
    def __len__(self):
        return sum(1 for key in self._data if self._expires.get(key, 0) > 0)
    
    def get(self, key, default=None):
        if key in self._data and self._expires.get(key, 0) > 0:
            return self._data[key]
        return default
    
    def pop(self, key, default=None):
        if key in self._data and self._expires.get(key, 0) > 0:
            value = self._data.pop(key)
            if key in self._order:
                self._order.remove(key)
            if key in self._expires:
                del self._expires[key]
            return value
        if default is not None:
            return default
        raise KeyError(key)
    
    def clear(self):
        super().clear()
        self._expires.clear()


def check(cache, model):
    assert len(cache) == len(model)
    assert list(cache) == list(model)
    for v in (-1, 0, 5, 15):
        assert (v in cache) == (v in model)
    if model:
        for i in (0, 1, len(model) - 1, -1, -len(model)):
            if i < len(model):
                pass


def test_fifo_random():
    rnd = random.Random(42)
    cache = FIFOCache(maxsize=5)
    model = FIFOModel()
    for _ in range(250):
        op = rnd.choice(["add", "get", "remove"])
        key = rnd.randrange(10)
        value = rnd.randrange(10)
        if op == "add":
            cache[key] = value
            model[key] = value
        elif op == "get":
            if key in model:
                assert cache[key] == model[key]
            else:
                with pytest.raises(KeyError):
                    cache[key]
        elif op == "remove":
            if key in model:
                del cache[key]
                del model[key]
        check(cache, model)










class FakeTimer:
    def __init__(self):
        self.time = 0
    
    def __call__(self):
        return self.time






