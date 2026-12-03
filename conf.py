"""Sphinx configuration of Documentation.

Only what is particular to this site. Everything else (extensions, intersphinx,
linkcheck, spelling, analytics, the theme options) is shared by all aimms help sites
and lives in sphinx-aimms-theme (sphinx_aimms_theme/site.py): change it there, for
every site at once. The pipeline fails on anything else in this file.
"""
from sphinx_aimms_theme.site import site_config

globals().update(site_config(
    title='Documentation',
    url='https://documentation.aimms.com/',
    home_page_title='AIMMS Documentation',
    home_page_description='AIMMS Documentation is a help resource containing detailed product documentation and other reference materials including user guide, function list, modeling manual, language reference.',
    home_search_suggestions='Cloud Portal, PRO REST API, Network License Server, Release notes, SENSAI, Data Exchange',
    section_icons={
        'platform/index': 'layers',
        'https://documentation.aimms.com/functionreference/index.html': 'function',
        'https://documentation.aimms.com/user-guide/index.html': 'book',
        'https://documentation.aimms.com/language-reference/index.html': 'code',
        'aimms_modeling': 'sigma',
        'https://documentation.aimms.com/webui/index.html': 'webui',
        'sensai/index': 'sparkle',
        'https://documentation.aimms.com/python-bridge/index.html': 'python',
        'https://documentation.aimms.com/aimmspy/index.html': 'python',
        'pro/index': 'server',
        'cloud/index': 'cloud',
        'dataintegration/index': 'exchange',
        'library-repository': 'books',
        'licsrv/index': 'key',
        'infosec/index': 'shield',
        'release-notes': 'release',
        'cloud/release-notes': 'release',
        'pro/release-notes': 'release',
        'pro-release-notes': 'release',
        'deprecation-table': 'hourglass',
        'https://elearning.aimms.com/': 'cap',
        'https://how-to.aimms.com/': 'check',
        'https://www.aimms.com/support/downloads/#aimms-dev-download': 'download',
        'https://www.aimms.com/support/downloads/#aimms-other-download': 'box',
    },
    repo_url='https://github.com/aimms/documentation',
    linkcheck_ignore=[
        'http://example.com/?.*',
        'https://icomoon.io/#preview-ultimate',
        'https://documentation\\.aimms\\.com/cloud/newportal-login-protection.*',
    ],
    extra_files=[
        'meta-index-file.txt',
        'siteindex.xml',
    ],
))
