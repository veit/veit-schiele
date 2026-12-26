# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html
# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information
import os

# Set canonical URL from the Read the Docs Domain
html_baseurl = os.environ.get("READTHEDOCS_CANONICAL_URL", "")

html_context = {}
# Tell Jinja2 templates the build is running on Read the Docs
if os.environ.get("READTHEDOCS", "") == "True":
    html_context["READTHEDOCS"] = True

project = "Veit Schiele"
copyright = "2025, Veit Schiele"
author = "Veit Schiele"
release = "2025.1.0"

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    "sphinx_design",
    "sphinxext.opengraph",
    "sphinx_copybutton",
    "sphinx_llm.txt",
    "sphinx_sitemap",
]

templates_path = ["_templates"]
exclude_patterns = ["README.rst", "lib/*"]


# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = "furo"

# Change default HTML title
html_title = "Veit Schiele"

html_static_path = ["_static"]
html_logo = "_static/images/logo/logo.png"
html_favicon = "_static/images/logo/favicon.ico"

# -- Furo options ------------------------------------------------------------
# https://pradyunsg.me/furo/customisation/

html_theme_options = {
    "sidebar_hide_name": True,
}

# -- sitemap configuration ---------------------------------------------------

sitemap_url_scheme = "{link}"
sitemap_excludes = [
    "404.html",
    "search.html",
    "genindex.html",
]
sitemap_show_lastmod = True


# -- Options for llms output -------------------------------------------------

llms_txt_full_build = True
# Write one Markdown copy per page (page.md) instead of two.
llms_txt_suffix_mode = "replace"
# Links are relative without a canonical URL, so local builds work too.
markdown_http_base = html_baseurl
