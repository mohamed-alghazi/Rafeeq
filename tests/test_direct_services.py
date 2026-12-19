"""Key-free service flows use the same authorization and write gate as the agent."""
from datetime import date, timedelta

from fastapi.testclient import TestClient

from rafeeq import api
from rafeeq.store import Store, DEMO_IDENTITIES


def setup(tmp_path, monkeypatch):
    monkeypatch.setattr(api, 'store', Store(tmp_path / 'db'))
    monkeypatch.delenv('OPENROUTER_API_KEY', raising=False)
    monkeypatch.delenv('OPENAI_API_KEY', raising=False)
    client = TestClient(api.app)
    headers = {'X-Rafeeq-Session': client.post('/api/visitors').json()['session_token']}
    return client, headers


def verify(client, headers):
    return client.post('/api/session/verify', headers=headers, json=DEMO_IDENTITIES['demo-user'])


def test_direct_fee_without_provider(tmp_path, monkeypatch):
    client, _ = setup(tmp_path, monkeypatch)
    result = client.post('/api/fees', json={'permit_type': 'SGN', 'area': 3, 'illuminated': True})
    assert result.json() == {'fee_sar': 750, 'rounded_area': 3, 'source': 'POL-02'}
    assert client.post('/api/fees', json={'permit_type': 'SGN', 'area': -1}).status_code == 422
    assert client.post('/api/fees', json={'permit_type': 'EVT', 'days': 1.5}).status_code == 422


def test_direct_application_requires_verification_and_ownership(tmp_path, monkeypatch):
    client, headers = setup(tmp_path, monkeypatch)
    request = {'action': 'application', 'application_id': 'MDR-1001'}
    assert client.post('/api/services', json=request).status_code == 401
    assert client.post('/api/services', headers=headers, json=request).status_code == 403
    assert verify(client, headers).status_code == 200
    assert client.post('/api/services', headers=headers, json=request).json()['result']['status'] == 'under_review'
    request['application_id'] = 'MDR-2001'
    assert client.post('/api/services', headers=headers, json=request).status_code == 409


def test_direct_refund_is_only_prepared_and_session_scoped(tmp_path, monkeypatch):
    client, headers = setup(tmp_path, monkeypatch)
    assert verify(client, headers).status_code == 200
    request = {'action': 'refund', 'application_id': 'MDR-1002'}
    result = client.post('/api/services', headers=headers, json=request).json()['result']
    assert result['amount_sar'] == 650 and result['requires_approval']
    assert api.store.counts('demo-user')['refunds'] == 0
    other = {'X-Rafeeq-Session': client.post('/api/visitors').json()['session_token']}
    assert verify(client, other).status_code == 200
    endpoint = '/api/proposals/' + result['proposal_id'] + '/decision'
    assert client.post(endpoint, headers=other, json={'approve': True}).status_code == 409
    assert client.post(endpoint, headers=headers, json={'approve': True}).status_code == 200
    assert client.post(endpoint, headers=headers, json={'approve': True}).status_code == 409
    assert api.store.counts('demo-user')['refunds'] == 1


def test_direct_inspection_and_reschedule(tmp_path, monkeypatch):
    client, headers = setup(tmp_path, monkeypatch)
    assert verify(client, headers).status_code == 200
    day = date.today() + timedelta(days=10)
    while day.weekday() in {4, 5}: day += timedelta(days=1)
    result = client.post('/api/services', headers=headers, json={
        'action': 'inspection', 'application_id': 'MDR-1001', 'day': day.isoformat()
    }).json()['result']
    assert api.store.counts('demo-user')['inspections'] == 0
    endpoint = '/api/proposals/' + result['proposal_id'] + '/decision'
    assert client.post(endpoint, headers=headers, json={'approve': True}).status_code == 200
    appointments = client.post('/api/services', headers=headers, json={
        'action': 'inspections', 'application_id': 'MDR-1001'
    }).json()['result']['inspections']
    assert len(appointments) == 1
    new_day = day + timedelta(days=7)
    change = client.post('/api/services', headers=headers, json={
        'action': 'reschedule', 'inspection_id': appointments[0]['inspection_id'], 'day': new_day.isoformat()
    }).json()['result']
    assert change['old_day'] == day.isoformat()
    assert client.post('/api/proposals/'+change['proposal_id']+'/decision', headers=headers, json={'approve': True}).status_code == 200
