"""Конфигурация Sphinx для документации проекта Terver Breakout."""

from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.abspath(".."))

project = 'Terver Breakout: Последний коллоквиум - зачетка на асфальте'
copyright = '2026, Colocvium Team'
author = 'Colocvium Team'
release = '1.0.0'

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
    "sphinx.ext.viewcode",
    ]

templates_path = ['_templates']
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']

language = 'ru'

html_theme = 'alabaster'
html_static_path = ['_static']
