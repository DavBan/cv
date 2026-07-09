
"""Lib package for CV_David_Bananier.

This package initializer exposes package metadata and a small convenience
function to get package information.
"""

__all__ = ["__version__", "__author__", "info", "__license__"]

__version__ = "0.0.1"
__author__ = "David Bananier"
__license__ = "GPL v3.0"

def info():
	"""Return basic package information as a dict."""
	return {"name": "CV_David_Bananier.Lib", "version": __version__, "author": __author__, "license": __license__}
