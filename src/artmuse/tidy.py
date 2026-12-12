import pandas as pd

COLOR_FIELDS = ["color", "css3", "hue", "percent", "spectrum"]
PEOPLE_FIELDS = [
    "personid",
    "name",
    "displayname",
    "role",
    "gender",
    "culture",
    "displaydate",
    "birthplace",
    "deathplace",
    "displayorder",
]


def expand_colors(client, objectids):
    """Return one row per object-colour pair.

    The API reports only ``colorcount`` on a normal object record. This
    function requests the colour palette itself and unnests it, so that the
    result can be grouped, averaged or plotted.

    Parameters
    ----------
    client : HarvardClient
        An authenticated client.
    objectids : iterable of int
        The objects whose palettes to fetch.

    Returns
    -------
    pandas.DataFrame
        Columns: ``objectid``, ``color``, ``css3``, ``hue``, ``percent``,
        ``spectrum``. One row per colour; objects with no palette are absent.
    """
    rows = []
    for objectid in objectids:
        payload = client._get(f"object/{objectid}", fields="objectid,colors")
        for entry in payload.get("colors") or []:
            row = {"objectid": objectid}
            row.update({k: entry.get(k) for k in COLOR_FIELDS})
            rows.append(row)

    if not rows:
        return pd.DataFrame(columns=["objectid"] + COLOR_FIELDS)
    return pd.DataFrame(rows)

def expand_people(client, objectids):
    """Return one row per object-person pair.

    An object record reports only ``peoplecount``. This function requests the
    people themselves and unnests them, so that artists, patrons and former
    owners can be counted, filtered or joined back to the objects.

    Parameters
    ----------
    client : HarvardClient
        An authenticated client.
    objectids : iterable of int
        The objects whose associated people to fetch.

    Returns
    -------
    pandas.DataFrame
        Columns: ``objectid`` plus the person fields. One row per person;
        an object can appear several times, once per associated person.
    """
    rows = []
    for objectid in objectids:
        payload = client._get(f"object/{objectid}", fields="objectid,people")
        for entry in payload.get("people") or []:
            row = {"objectid": objectid}
            row.update({k: entry.get(k) for k in PEOPLE_FIELDS})
            rows.append(row)

    if not rows:
        return pd.DataFrame(columns=["objectid"] + PEOPLE_FIELDS)
    return pd.DataFrame(rows)