import pandas as pd

DEFAULT_FIELDS = [
    "objectid",
    "title",
    "dated",
    "datebegin",
    "dateend",
    "century",
    "culture",
    "classification",
    "medium",
    "technique",
    "department",
    "division",
    "creditline",
    "colorcount",
    "peoplecount",
    "imagecount",
    "totalpageviews",
]


def get_objects(client, max_records=100, fields=None, **filters):
    """Fetch art objects and return them as a tidy DataFrame.

    Parameters
    ----------
    client : HarvardClient
        An authenticated client.
    max_records : int, optional
        How many objects to fetch. ``None`` fetches everything the filters
        match, which can be tens of thousands of records.
    fields : list of str, optional
        Columns to keep. Defaults to a readable subset of the record.
    **filters
        Query parameters for the API, for example ``classification="Paintings"``,
        ``century="19th century"`` or ``culture="French"``.

    Returns
    -------
    pandas.DataFrame
        One row per object.

    Examples
    --------
    >>> client = HarvardClient()
    >>> df = get_objects(client, classification="Paintings", max_records=50)
    >>> df.shape
    (50, 17)
    """
    records = client._paginate("object", max_records=max_records, **filters)

    if not records:
        return pd.DataFrame(columns=fields or DEFAULT_FIELDS)

    df = pd.DataFrame(records)

    keep = fields if fields is not None else DEFAULT_FIELDS
    keep = [c for c in keep if c in df.columns]
    return df[keep]