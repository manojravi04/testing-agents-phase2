from student.strategies.generation import generate_candidate_tests


def _contract_plan():
    plan = [
        {'module': 'cachetools.func', 'function': name, 'class_name': None}
        for name in ('fifo_cache', 'lfu_cache', 'lru_cache', 'mru_cache',
                     'rr_cache', 'ttl_cache')
    ]
    plan.append({'module': 'cachetools', 'function': 'cached', 'class_name': None})
    for cls in ('TTLCache', 'TLRUCache'):
        for name in ('__init__', '__setitem__', '__delitem__', 'expire'):
            plan.append({'module': 'cachetools', 'class_name': cls, 'function': name})
    return plan


def test_phase19_emits_public_cache_api_candidate():
    generated = generate_candidate_tests(_contract_plan())
    matches = [c for c in generated if c['technique'] == 'public_decorator_and_expiry_contracts']
    assert len(matches) == 1
    assert 'test_cached_statistics_and_clear' in matches[0]['source']
    assert 'test_tlru_deletion_expiration_boundary' in matches[0]['source']


def test_phase19_requires_complete_api_evidence():
    for plan in (_contract_plan()[:-1], [{'module': 'other.func', 'function': 'lru_cache'}], []):
        generated = generate_candidate_tests(plan)
        assert not any(c['technique'] == 'public_decorator_and_expiry_contracts' for c in generated)
