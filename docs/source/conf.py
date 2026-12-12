project = "artmuse"
copyright = "2026, Wenyi Shao"
author = "Wenyi Shao"
release = "0.1.0"

extensions = [
    "autoapi.extension",
    "sphinx.ext.napoleon",
    "myst_nb",
]

autoapi_dirs = ["../../src"]
autoapi_ignore = ["*/.ipynb_checkpoints/*"]

html_theme = "sphinx_rtd_theme"

exclude_patterns = ["_build"]