# Configuration file for the Sphinx documentation builder.

import os
import sys
import django

# Add project root to Python path
sys.path.insert(0, os.path.abspath('../..'))

# Set Django settings module
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'stickynotes_project.settings')


# Setup Django
django.setup()

# -- Project information -----------------------------------------------------

project = 'Sticky Notes'
copyright = '2026, Mpho Kgooa'
author = 'Mpho Kgooa'

# -- General configuration ---------------------------------------------------

extensions = [
    'sphinx.ext.autodoc',
    'sphinx.ext.napoleon',
]

templates_path = ['_templates']
exclude_patterns = []

# -- Options for HTML output -------------------------------------------------

html_theme = 'alabaster'
html_static_path = ['_static']
