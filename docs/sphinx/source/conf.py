"""Sphinx configuration for Community Tourist Assistant documentation."""

from __future__ import annotations

from datetime import datetime
from pathlib import Path
import os
import sys

import django


PROJECT_ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(PROJECT_ROOT))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "community_tourism.settings")
django.setup()

project = "Community Tourist Assistant"
author = "Community Tourist Assistant Team"
copyright = f"{datetime.now():%Y}, {author}"

release = "1.0"
version = "1.0"

extensions = [
    "rinoh.frontend.sphinx",
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
]

templates_path = ["_templates"]
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]

if os.environ.get("SPHINX_SKIP_API") == "1":
    exclude_patterns.append("api.rst")

if os.environ.get("SPHINX_PDF_API") == "1":
    tags.add("pdf_api")

html_theme = "alabaster"
html_static_path = ["_static"]

autodoc_member_order = "bysource"
autodoc_typehints = "description"
napoleon_google_docstring = False
napoleon_numpy_docstring = False


def _maybe_hide_signatures(app, what, name, obj, options, signature, return_annotation):
    """Optionally suppress signatures for PDF builds to improve rinoh compatibility."""
    if os.environ.get("SPHINX_HIDE_SIGNATURES") == "1" and what in {"function", "method", "class"}:
        return "", ""
    return signature, return_annotation


def setup(app):
    app.connect("autodoc-process-signature", _maybe_hide_signatures)

# rinohtype PDF defaults
rinoh_documents = [
    (
        "index",
        "community_tourist_assistant",
        "Community Tourist Assistant Technical Documentation",
        author,
    ),
]
