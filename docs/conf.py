# Configuration Sphinx — Cours Introduction à Python CESAG
# ==========================================================

import os
import sys

# -- Infos du projet ----------------------------------------------------------
project = "Introduction à la Programmation avec Python"
copyright = "2026, CESAG — Dakar"
author = "CESAG — Licence 1 MIAGE"
release = "2025-2026"
language = "fr"

# -- Extensions ---------------------------------------------------------------
extensions = [
    "myst_parser",
]

myst_enable_extensions = [
    "colon_fence",
    "deflist",
    "tasklist",
    "html_image",
]

# -- Fichiers sources ---------------------------------------------------------
source_suffix = {
    ".rst": "restructuredtext",
    ".md": "markdown",
}
templates_path = ["_templates"]
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]

# -- Thème HTML ---------------------------------------------------------------
html_theme = "furo"
html_static_path = ["_static"]
html_css_files = ["custom.css"]

html_theme_options = {
    "light_css_variables": {
        "color-brand-primary": "#1A7A2A",
        "color-brand-content": "#1A7A2A",
        "color-sidebar-background": "#f4f9f4",
        "color-sidebar-background-border": "#c8dfc8",
        "color-sidebar-caption-text": "#1A7A2A",
        "color-sidebar-link-text": "#2c2c2c",
        "color-sidebar-link-text--top-level": "#111111",
        "color-sidebar-item-background--hover": "#dceede",
        "color-sidebar-item-background--current": "#E8420A",
        "color-sidebar-item-expander-background": "transparent",
        "color-sidebar-item-expander-background--hover": "#dceede",
        "color-background-primary": "#ffffff",
        "color-background-secondary": "#f7faf7",
        "color-background-border": "#dde8dd",
        "color-foreground-primary": "#1c1c1c",
        "color-foreground-secondary": "#444444",
        "color-foreground-muted": "#666666",
        "color-code-background": "#f4f8f4",
        "color-code-foreground": "#1c2e1c",
        "color-link": "#1A7A2A",
        "color-link--hover": "#E8420A",
        "color-link-underline": "transparent",
        "color-link-underline--hover": "#E8420A",
        "color-highlighted-background": "#fff5ef",
        "color-highlighted-text": "#2e1a10",
    },
    "sidebar_hide_name": False,
    "navigation_with_keys": True,
}

html_title = "Cours Python — CESAG L1 MIAGE"
html_short_title = "Python CESAG"

html_meta = {
    "description": "Support de cours Introduction à la Programmation avec Python — Licence 1 MIAGE, CESAG Dakar",
    "keywords": "Python, programmation, POO, pandas, CESAG, MIAGE, Dakar",
    "author": "PATRICK LIONNEL DOOKO - Model Technologie",
}

# -- Export PDF ---------------------------------------------------------------
# xelatex est requis : pdflatex ne peut pas gérer Unicode > U+00FF (emojis, etc.)
latex_engine = "xelatex"

latex_elements = {
    "papersize": "a4paper",
    "pointsize": "11pt",
    # fontspec remplace inputenc/fontenc/lmodern pour xelatex
    "fontpkg": r"""
\usepackage{fontspec}
\setmainfont{DejaVu Serif}
\setsansfont{DejaVu Sans}
\setmonofont[Scale=0.88]{DejaVu Sans Mono}
""",
    # Désactiver les packages pdflatex-only
    "inputenc": "",
    "utf8extra": "",
    "preamble": r"""
\setcounter{tocdepth}{3}
\usepackage[french]{babel}
\usepackage{microtype}
\usepackage{xcolor}
\usepackage{newunicodechar}

\definecolor{cesagvert}{HTML}{1A7A2A}
\definecolor{cesagorange}{HTML}{E8420A}

% ── Substitutions emoji → texte pour le PDF ──────────────────────────────────
% Emojis (hors BMP, absents de DejaVu)
\newunicodechar{✅}{\textcolor{cesagvert}{\textbf{[OK]}}}
\newunicodechar{❌}{\textcolor{red}{\textbf{[X]}}}
\newunicodechar{⚠}{\textcolor{cesagorange}{\textbf{[!]}}}
\newunicodechar{💡}{\textsf{[i]}}
\newunicodechar{🔁}{\textsf{[>>]}}
\newunicodechar{🖥}{\textsf{[Ecran]}}
\newunicodechar{💻}{\textsf{[PC]}}
\newunicodechar{📖}{\textsf{[Cours]}}
\newunicodechar{🐍}{\textsf{[Py]}}
\newunicodechar{🔷}{\textsf{[P2]}}
\newunicodechar{📋}{\textsf{[Plan]}}
\newunicodechar{🚀}{\textsf{[Go]}}
\newunicodechar{🎲}{\textsf{[Jeu]}}
\newunicodechar{📈}{\textsf{[\textasciicircum{}]}}
\newunicodechar{📉}{\textsf{[v]}}
\newunicodechar{🎉}{\textsf{[OK!]}}
\newunicodechar{📱}{\textsf{[Mobile]}}
\newunicodechar{📧}{\textsf{[Email]}}
\newunicodechar{📍}{\textsf{[Loc.]}}
\newunicodechar{📁}{\textsf{[Dir]}}
\newunicodechar{🔍}{\textsf{[?]}}
\newunicodechar{🔧}{\textsf{[Config]}}
\newunicodechar{🌟}{\textsf{[*]}}
\newunicodechar{📦}{\textsf{[Pkg]}}
% Symboles mathématiques et typographiques
\newunicodechar{★}{$\bigstar$}
\newunicodechar{☐}{$\square$}

\usepackage[colorlinks=true,
            linkcolor=cesagvert,
            urlcolor=cesagvert,
            citecolor=cesagvert]{hyperref}
\setlength{\parskip}{0.5em}
\setlength{\parindent}{0pt}
""",
    "sphinxsetup": r"""
        TitleColor={named}{cesagvert},
        verbatimwithframe=false,
        verbatimhintsturnover=false,
    """,
    "maketitle": r"""
\begin{titlepage}
\centering
\vspace*{2cm}
{\color{cesagvert}\rule{\textwidth}{2pt}}\par
\vspace{1cm}
{\LARGE\bfseries\color{cesagvert}
Introduction à la Programmation\\[0.4em]
avec Python\par}
\vspace{0.8cm}
{\color{cesagorange}\rule{\textwidth}{1pt}}\par
\vspace{1.2cm}
{\large CESAG --- Centre Africain d'Études Supérieures en Gestion\\
Licence 1 MIAGE --- Dakar, Sénégal\par}
\vspace{0.6cm}
{\large Année académique 2025--2026\par}
\vfill
{\small\color{gray} Support de cours --- Patrick Lionnel Dooko --- Model Technologie}
\end{titlepage}
""",
    "extraclassoptions": "openany",
}

latex_documents = [
    (
        "index",
        "cours-python-cesag.tex",
        "Introduction à la Programmation avec Python",
        "CESAG — Licence 1 MIAGE",
        "manual",
    ),
]

numfig = True

# -- Export ePub --------------------------------------------------------------
epub_title = "Introduction à la Programmation avec Python"
epub_author = "CESAG — Licence 1 MIAGE"
epub_publisher = "CESAG — Centre Africain d'Études Supérieures en Gestion, Dakar"
epub_copyright = "2026, CESAG — Dakar"
epub_language = "fr"
epub_uid = "cesag-cours-python-2025-2026"
epub_show_urls = "no"
