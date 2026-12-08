import os
import time
import requests

class HarvardClient:
    """A client for the Harvard Art Museums API."""

    BASE_URL = "https://api.harvardartmuseums.org"

    def __init__(self, api_key=None, daily_limit=2500):
        if api_key is None:
            api_key = os.environ.get("HARVARD_API_KEY")
        if not api_key:
            raise RuntimeError(
                "No API key found. Set the HARVARD_API_KEY environment "
                "variable, or pass api_key= when creating the client. "
                "Request a free key at https://harvardartmuseums.org/collections/api"
            )
        self.api_key = api_key
        self.daily_limit = daily_limit
        self._calls = 0

    def _get(self, resource, **params):
        """Send one GET request to the API and return the parsed JSON.

        Parameters
        ----------
        resource : str
            The API resource, for example "object" or "person".
        **params
            Query parameters passed on to the API, for example
            ``classification="Paintings"`` or ``size=10``.
        """
        if self._calls >= self.daily_limit:
            raise RuntimeError(
                f"Daily limit of {self.daily_limit} API calls reached."
            )

        url = f"{self.BASE_URL}/{resource}"
        params = {**params, "apikey": self.api_key}

        for attempt in range(5):
            response = requests.get(url, params=params, timeout=30)

            if response.status_code == 429:
                wait = int(response.headers.get("Retry-After", 2 ** attempt))
                time.sleep(wait)
                continue

            if response.status_code in (401, 403):
                raise RuntimeError(
                    "The API rejected the key. Check HARVARD_API_KEY."
                )

            response.raise_for_status()
            self._calls += 1
            return response.json()

        raise RuntimeError(f"Too many rate-limit responses for {url}")

    def _paginate(self, resource, max_records=None, page_size=100, **params):
        """Collect records across pages until the API runs out or the limit is hit.

        Parameters
        ----------
        resource : str
            The API resource, for example "object".
        max_records : int, optional
            Stop once this many records have been collected. ``None`` means
            fetch everything the query matches.
        page_size : int
            Records per request. The API allows at most 100.
        **params
            Query parameters passed on to the API.
        """
        records = []
        page = 1

        while True:
            payload = self._get(resource, size=page_size, page=page, **params)
            batch = payload.get("records", [])
            records.extend(batch)

            if max_records is not None and len(records) >= max_records:
                return records[:max_records]

            if not payload.get("info", {}).get("next"):
                return records

            page += 1