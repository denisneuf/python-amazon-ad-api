# Configuration file for the Sphinx documentation builder.
#
# This file only contains a selection of the most common options. For a full
# list see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html
import inspect
# -- Path setup --------------------------------------------------------------

# If extensions (or modules to document with autodoc) are in another directory,
# add these directories to sys.path here. If the directory is relative to the
# documentation root, use os.path.abspath to make it absolute, like shown here.


import datetime
import os
import sys

sys.path.insert(0, os.path.abspath('.'))

currentdir = os.path.dirname(os.path.abspath(inspect.getfile(inspect.currentframe())))
parentdir = os.path.dirname(currentdir)
sys.path.insert(0, parentdir)
import ad_api
from ad_api.version import __version__

# -- Project information -----------------------------------------------------

# -- Project information -----------------------------------------------------
project = 'Python Amazon Advertising API'
# The end year follows the build date, so it never needs editing again.
copyright = f'2021 - {datetime.date.today().year}, Daniel Alvaro'
author = 'Daniel Alvaro'
release = __version__
version = __version__

# -- General configuration ---------------------------------------------------

# Add any Sphinx extension module names here, as strings. They can be
# extensions coming with Sphinx (named 'sphinx.ext.*') or your custom
# ones.
extensions = [
    'sphinx_rtd_theme',
    'sphinx.ext.autodoc',
    'sphinx.ext.coverage',
    'sphinx.ext.napoleon',
    'sphinx.ext.autosummary',
    'autoclasstoc',
]


# Add any paths that contain templates here, relative to this directory.
templates_path = ['_templates']

# List of patterns, relative to source directory, that match files and
# directories to ignore when looking for source files.
# This pattern also affects html_static_path and html_extra_path.
exclude_patterns = ['_build', '_legacy', 'Thumbs.db', '.DS_Store']
autodoc_default_options = {"members": True, "undoc-members": True, 'member-order': 'bysource'}
# html_theme_options = {
#     "collapse_navigation": False
# }
# -- Options for HTML output -------------------------------------------------

# The theme to use for HTML and HTML Help pages.  See the documentation for
# a list of builtin themes.
#
html_theme = 'sphinx_rtd_theme'

html_theme_options = {
    'collapse_navigation': False,
    'sticky_navigation': True,
    'navigation_depth': 4,
}

# Alabaster theme options, kept for reference in case we switch back.
# html_theme = 'alabaster'
# html_theme_options = {
#     'github_button': True,
#     'github_banner': True,
#     'description': '''
# A wrapper to access Amazon's Advertising API with an easy-to-use interface.
#     ''',
#     'donate_url': 'https://github.com/sponsors/denisneuf',
#     'github_user': 'denisneuf',
#     'github_repo': 'python-amazon-ad-api',
#     'github_type': 'star',  # watch|star|fork
#     'fixed_sidebar': True,
# }
# Add any paths that contain custom static files (such as style sheets) here,
# relative to this directory. They are copied after the builtin static files,
# so a file named "default.css" will overwrite the builtin "default.css".
html_static_path = ['_static']
html_css_files = ['css/custom.css']


napoleon_google_docstring = True
napoleon_numpy_docstring = False
napoleon_include_init_with_doc = False
napoleon_include_private_with_doc = True
napoleon_include_special_with_doc = True
napoleon_use_admonition_for_examples = True
napoleon_use_admonition_for_notes = True
napoleon_use_admonition_for_references = False
napoleon_use_ivar = False
napoleon_use_param = True
napoleon_use_rtype = True
napoleon_preprocess_types = False
napoleon_type_aliases = None
napoleon_attr_annotations = True