# artmuse

Documentation: https://artmuse.readthedocs.io/

Harvard Art Museums has opened up its collections data, covering several types of resources: objects, persons, exhibitions, galleries, and publications. Each object record includes its date, culture, medium, classification, and associated people, along with color information extracted automatically by the system.

When researchers want to pull metadata in bulk by period, culture, or medium, they currently have to deal with API keys, pagination, and nested JSON on their own. artmuse wraps all of that up and provides functions that filter by these criteria and return a tidy pandas DataFrame directly.

For example, a researcher could retrieve the metadata of all French paintings from 1800 to 1900, or expand the color distribution of objects under a given classification into a long-format table.

## Installation

```bash
pip install -i https://test.pypi.org/simple/ artmuse
```

## Getting an API key

Request a free key at https://harvardartmuseums.org/collections/api

artmuse reads the key from the `HARVARD_API_KEY` environment variable:

```bash
export HARVARD_API_KEY="your-key-here"
```

The key is never stored in the package or in your code.

## Quick start

```python
from artmuse import HarvardClient, get_objects
from artmuse.tidy import expand_colors

client = HarvardClient()

df = get_objects(client, classification="Paintings", culture="French", max_records=50)
print(df.shape)

colors = expand_colors(client, df["objectid"].head(5))
print(colors.head())
```

## What artmuse adds

Two earlier projects wrap this API: [final-project-shiyinglai](https://pypi.org/project/final-project-shiyinglai/) and [HarvardArtMuseums_API_Client](https://github.com/oliviahs/HarvardArtMuseums_API_Client). artmuse differs in that it follows the API's next link to page through results automatically, unnests the colour palettes and associated people that an object record reports only as counts, counts calls against the 2,500-per-day limit and backs off on HTTP 429, and ships a documentation site built from the docstrings.

## Data source

Data comes from the [Harvard Art Museums](https://harvardartmuseums.org/) API and is subject to their [terms of use](https://harvardartmuseums.org/collections/api). Content retrieved through this package may not be cached for more than two weeks, and any published use must credit the Harvard Art Museums and link back to the museums' site.

## License

MIT