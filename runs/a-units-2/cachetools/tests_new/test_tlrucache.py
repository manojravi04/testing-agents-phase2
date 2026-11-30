import pytest
from cachetools import TLRUCache








def test_contains_at_expiration():
    """Test that __contains__ returns False at exact expiration time.
    
    From the code: return self.timer() < item.expires
    At timer() == expires, item should be considered expired.
    """
    cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 100)
    cache["key"] = "value"
    # timer=100, expires=100, 100 < 100 is False
    assert "key" not in cache


def test_contains_after_expiration():
    """Test that __contains__ returns False after expiration.
    
    From the code: return self.timer() < item.expires
    """
    cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 100)
    cache["key"] = "value"
    # timer=200, expires=100, 200 < 100 is False
    assert "key" not in cache






def test_getitem_after_expiration():
    """Test that __getitem__ raises KeyError after expiration.
    
    From the code: expired = not (self.timer() <= item.expires)
    At timer() > expires, item is expired.
    """
    cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 100)
    cache["key"] = "value"
    # timer=200, expires=100, not (200 <= 100) = not False = True
    with pytest.raises(KeyError):
        cache["key"]




def test_setitem_after_expiration():
    """Test that __setitem__ rejects item after expiration time.
    
    From the code: if not (time <= expires): return
    At time > expires, item should be rejected.
    """
    cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 100)
    # timer=200, expires=100, not (200 <= 100) = True, so item rejected
    cache["key"] = "value"
    assert "key" not in cache






def test_expire_with_time_none():
    """Test that expire uses timer() when time=None.
    
    From the code: if time is not None: time = self.timer()
    """
    cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 100)
    cache["key"] = "value"
    # expire(None) should use timer() which returns 100
    # At time=100, item is not expired (100 < 100 is False, so not expired)
    expired = cache.expire(None)
    assert len(expired) == 0


def test_expire_with_time_parameter():
    """Test that expire uses provided time parameter.
    
    From the code: if time is not None: time = self.timer()
    """
    cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 100)
    cache["key"] = "value"
    # expire(200) should check at time 200
    # At time=200, item is expired (200 < 100 is False)
    expired = cache.expire(200)
    assert len(expired) == 1
    assert expired[0][0] == "key"


def test_expire_at_exact_time():
    """Test that expire removes items at exact expiration time.
    
    From the code: while order and (order[0].removed or not (time < order[0].expires))
    At time == expires, time < expires is False, so item is removed.
    """
    cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 100)
    cache["key"] = "value"
    # expire(100) should remove the item (100 < 100 is False)
    expired = cache.expire(100)
    assert len(expired) == 1
    assert expired[0][0] == "key"




def test_delitem_after_expiration():
    """Test that __delitem__ raises KeyError after expiration time.
    
    From the code: if not (time <= item.expires): raise KeyError(key)
    At time > expires, not (time <= expires) = True, so KeyError raised.
    """
    cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 100)
    cache["key"] = "value"
    # At time=200, expires=100, not (200 <= 100) = True, so KeyError raised
    with pytest.raises(KeyError):
        del cache["key"]
