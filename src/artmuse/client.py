import os


class HarvardClient:
    """A client for the Harvard Art Museums API."""

    BASE_URL = "https://api.harvardartmuseums.org"

    def __init__(self, api_key=None):
        if api_key is None:
            api_key = os.environ.get("HARVARD_API_KEY")
        if not api_key:
            raise RuntimeError(
                "No API key found. Set the HARVARD_API_KEY environment "
                "variable, or pass api_key= when creating the client. "
                "Request a free key at https://harvardartmuseums.org/collections/api"
            )
        self.api_key = api_key
        self._calls = 0