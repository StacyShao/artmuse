from artmuse.client import HarvardClient
from artmuse.tidy import expand_colors, expand_people


def test_expand_colors_unnests_palette(monkeypatch):
    """Each colour in an object's palette becomes one row, keyed by objectid."""
    payloads = {
        1: {"objectid": 1, "colors": [
            {"color": "#aaa", "hue": "Grey", "percent": 0.6, "css3": "#aaaaaa", "spectrum": "#111"},
            {"color": "#bbb", "hue": "White", "percent": 0.4, "css3": "#bbbbbb", "spectrum": "#222"},
        ]},
        2: {"objectid": 2, "colors": [
            {"color": "#ccc", "hue": "Blue", "percent": 1.0, "css3": "#cccccc", "spectrum": "#333"},
        ]},
    }

    def fake_get(self, resource, **params):
        objectid = int(resource.split("/")[1])
        return payloads[objectid]

    monkeypatch.setattr(HarvardClient, "_get", fake_get)

    client = HarvardClient(api_key="test-key")
    colors = expand_colors(client, [1, 2])

    assert len(colors) == 3
    assert list(colors["objectid"]) == [1, 1, 2]
    assert colors.loc[0, "hue"] == "Grey"


def test_expand_colors_skips_objects_without_palette(monkeypatch):
    """An object with no colours contributes no rows."""
    monkeypatch.setattr(
        HarvardClient, "_get", lambda self, resource, **kw: {"objectid": 1, "colors": None}
    )

    client = HarvardClient(api_key="test-key")
    colors = expand_colors(client, [1])

    assert len(colors) == 0
    assert "objectid" in colors.columns


def test_expand_people_unnests_people(monkeypatch):
    """Each associated person becomes one row."""
    monkeypatch.setattr(
        HarvardClient,
        "_get",
        lambda self, resource, **kw: {
            "objectid": 7,
            "people": [
                {"personid": 100, "name": "Artist One", "role": "Artist"},
                {"personid": 200, "name": "Patron Two", "role": "Patron"},
            ],
        },
    )

    client = HarvardClient(api_key="test-key")
    people = expand_people(client, [7])

    assert len(people) == 2
    assert list(people["role"]) == ["Artist", "Patron"]