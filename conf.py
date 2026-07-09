# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'gechlab'
copyright = '2026, gech lab'
author = 'gech lab'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = []

templates_path = ['_templates']
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']



# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'furo'
html_static_path = ['_static']

html_sidebars = {
    "**": [
        "sidebar/scroll-start.html",
        "sidebar/brand.html",
        "sidebar/search.html",
        "sidebar/navigation.html",
        "sidebar/ethical-ads.html",
        "sidebar/scroll-end.html",
    ]
}


html_theme_options = {
    "light_logo": "logo-light-mode.png",
    "dark_logo": "logo-dark-mode.png",
    "sidebar_hide_name": True,
    "light_css_variables": {
        "color-brand-primary": "#d45500",
        "color-brand-content": "#008000",           
        "color-brand-visited": "#008000",           
        "color-reference-external": "#d45500",
        "color-background-primary": "#f2f2f2",
#        "color-announcement-background": "#008000"
#        "color-brand-content": "#CC3333",
#        "color-admonition-background": "orange",
    },
    "announcement": ''
    '<a href="https://distad.unimi.it" style="text-decoration: none"><img src="_static/marchio-18_logo-dip.png"></img></a>',
    "footer_icons": [
        {
            "name": "GitHubXXX",
            "url": "https://github.com/my-org/my-project",
            "html": """
                <svg ...>...</svg>
            """,
            "class": "",
        },
        {
            "name": "Website",
            "url": "https://example.com",
            "html": """
                <svg ...>...</svg>
            """,
            "class": "",
        },
    ],   
}

html_css_files = [
    "https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.7.2/css/all.min.css",
    "custom.css"
]

# Enable inline html raw
rst_prolog = """
.. role:: raw-html(raw)
   :format: html
"""

# Hide the "show source" link
html_show_sourcelink = False

copyright = '2026, GECH Lab.'

html_last_updated_fmt = '%d %b %Y'

html_title = "GECH lab."


