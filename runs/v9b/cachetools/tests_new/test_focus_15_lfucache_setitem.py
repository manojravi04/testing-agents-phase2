import pytest
from cachetools import LFUCache


def test_lfu_setitem_basic_two_items():
    """Test basic setitem with cache size 2, no eviction."""
    cache = LFUCache(maxsize=2)
    cache[1] = 10
    cache[2] = 20
    
    assert len(cache) == 2
    assert cache[1] == 10
    assert cache[2] == 20


def test_lfu_setitem_eviction_first_item():
    """Test eviction when cache is full and first item is least used."""
    # Step by step:
    # - Add 1 (counter for 1 becomes -1)
    # - Add 2 (counter for 2 becomes -1)
    # - Add 3 (cache full, evict item with lowest counter value)
    # - Both 1 and 2 have same counter, evict first one added
    cache = LFUCache(maxsize=2)
    cache[1] = 10
    cache[2] = 20
    cache[3] = 30
    
    assert len(cache) == 2
    assert cache[2] == 20
    assert cache[3] == 30
    assert 1 not in cache


def test_lfu_setitem_update_existing_key():
    """Test updating an existing key in the cache."""
    # Step by step:
    # - Add 1 (counter for 1 becomes -1)
    # - Update 1 to new value (counter for 1 becomes -2)
    # - Add 2 (counter for 2 becomes -1)
    # - Cache has 2 items, 1 has lower counter
    cache = LFUCache(maxsize=2)
    cache[1] = 10
    cache[1] = 20
    cache[2] = 30
    
    assert len(cache) == 2
    assert cache[1] == 20
    assert cache[2] == 30


def test_lfu_setitem_three_items_eviction():
    """Test eviction with maxsize 3, three items added."""
    # Step by step:
    # - Add 1, 2, 3 (each counter becomes -1)
    # - Add 4 (cache full, evict one item)
    # - All three have same counter, evict first one added
    cache = LFUCache(maxsize=3)
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3
    cache[4] = 4
    
    assert len(cache) == 3
    assert cache[2] == 2
    assert cache[3] == 3
    assert cache[4] == 4
    assert 1 not in cache


def test_lfu_setitem_four_items_eviction():
    """Test eviction with maxsize 3, four items added."""
    # Step by step:
    # - Add 1, 2, 3 (each counter becomes -1)
    # - Add 4 (evict 1, 1 and 2 and 3 have same counter, evict 1)
    # - Add 5 (evict 2, 2 and 3 and 4 have same counter, evict 2)
    cache = LFUCache(maxsize=3)
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3
    cache[4] = 4
    cache[5] = 5
    
    assert len(cache) == 3
    assert cache[3] == 3
    assert cache[4] == 4
    assert cache[5] == 5
    assert 1 not in cache
    assert 2 not in cache


def test_lfu_setitem_many_items_sequential():
    """Test sequential additions with maxsize 5."""
    # Step by step:
    # - Add 1-5 (cache full, each counter -1)
    # - Add 6 (evict 1)
    # - Add 7 (evict 2)
    # - Add 8 (evict 3)
    # - Add 9 (evict 4)
    # - Add 10 (evict 5)
    # Final: 6, 7, 8, 9, 10 remain
    cache = LFUCache(maxsize=5)
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3
    cache[4] = 4
    cache[5] = 5
    cache[6] = 6
    cache[7] = 7
    cache[8] = 8
    cache[9] = 9
    cache[10] = 10
    
    assert len(cache) == 5
    assert cache[6] == 6
    assert cache[7] == 7
    assert cache[8] == 8
    assert cache[9] == 9
    assert cache[10] == 10
    assert 1 not in cache
    assert 2 not in cache
    assert 3 not in cache
    assert 4 not in cache
    assert 5 not in cache


def test_lfu_setitem_maxsize_one():
    """Test LFU cache with maxsize of 1."""
    # Step by step:
    # - Add 1 (counter -1)
    # - Add 2 (evict 1, counter -1)
    # - Add 3 (evict 2, counter -1)
    cache = LFUCache(maxsize=1)
    cache[1] = 10
    cache[2] = 20
    cache[3] = 30
    
    assert len(cache) == 1
    assert cache[3] == 30
    assert 1 not in cache
    assert 2 not in cache