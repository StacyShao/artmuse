import pytest

from artmuse.client import HarvardClient


def test_client_reads_key_from_environment(monkeypatch):
    monkeypatch.setenv("HARVARD_API_KEY", "test-key")
    client = HarvardClient()
    assert client.api_key == "test-key"


def test_client_accepts_key_argument(monkeypatch):
    monkeypatch.delenv("HARVARD_API_KEY", raising=False)
    client = HarvardClient(api_key="passed-in")
    assert client.api_key == "passed-in"


def test_client_raises_without_key(monkeypatch):
    monkeypatch.delenv("HARVARD_API_KEY", raising=False)
    with pytest.raises(RuntimeError):
        HarvardClient()

def test_paginate_follows_next_until_absent(monkeypatch):
    """_paginate should keep requesting pages while info.next is present."""
    pages = [
        {"info": {"next": "page2"}, "records": [{"objectid": 1}, {"objectid": 2}]},
        {"info": {"next": "page3"}, "records": [{"objectid": 3}, {"objectid": 4}]},
        {"info": {}, "records": [{"objectid": 5}]},
    ]
    calls = []

    def fake_get(self, resource, **params):
        calls.append(params.get("page"))
        return pages[params["page"] - 1]

    monkeypatch.setattr(HarvardClient, "_get", fake_get)

    client = HarvardClient(api_key="test-key")
    records = client._paginate("object")

    assert len(records) == 5
    assert calls == [1, 2, 3]


def test_paginate_stops_at_max_records(monkeypatch):
    """_paginate should stop once max_records is reached, even if more pages exist."""
    def fake_get(self, resource, **params):
        return {"info": {"next": "more"}, "records": [{"objectid": i} for i in range(100)]}

    monkeypatch.setattr(HarvardClient, "_get", fake_get)

    client = HarvardClient(api_key="test-key")
    records = client._paginate("object", max_records=150)

    assert len(records) == 150