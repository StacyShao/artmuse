import pandas as pd

from artmuse.client import HarvardClient
from artmuse.objects import get_objects, DEFAULT_FIELDS


def test_get_objects_returns_dataframe(monkeypatch):
    """get_objects should turn records into a DataFrame with the default columns."""
    records = [
        {"objectid": 1, "title": "A", "culture": "French", "extra": "dropped"},
        {"objectid": 2, "title": "B", "culture": "Dutch", "extra": "dropped"},
    ]

    monkeypatch.setattr(HarvardClient, "_paginate", lambda self, resource, **kw: records)

    client = HarvardClient(api_key="test-key")
    df = get_objects(client)

    assert isinstance(df, pd.DataFrame)
    assert len(df) == 2
    assert "extra" not in df.columns
    assert list(df["title"]) == ["A", "B"]


def test_get_objects_honours_fields(monkeypatch):
    """A caller can choose which columns to keep."""
    records = [{"objectid": 1, "title": "A", "culture": "French"}]

    monkeypatch.setattr(HarvardClient, "_paginate", lambda self, resource, **kw: records)

    client = HarvardClient(api_key="test-key")
    df = get_objects(client, fields=["objectid", "culture"])

    assert list(df.columns) == ["objectid", "culture"]


def test_get_objects_handles_empty_result(monkeypatch):
    """An empty result should still return a DataFrame with the expected columns."""
    monkeypatch.setattr(HarvardClient, "_paginate", lambda self, resource, **kw: [])

    client = HarvardClient(api_key="test-key")
    df = get_objects(client)

    assert len(df) == 0
    assert list(df.columns) == DEFAULT_FIELDS