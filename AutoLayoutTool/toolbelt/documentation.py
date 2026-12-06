# -*- coding: utf-8 -*-
"""
/***************************************************************************
 AutoLayoutTool
                                 A QGIS plugin
 URL of the online documentation, in the language of the QGIS interface.

 Pure Python (no QGIS): tested without QGIS.
                             -------------------
        copyright            : (c) 2021-2026 by Sylvain Théry
        email                : sylvain.thery@cnrs.fr
 ***************************************************************************/

/***************************************************************************
 *                                                                         *
 *   This program is free software; you can redistribute it and/or modify  *
 *   it under the terms of the GNU General Public License as published by  *
 *   the Free Software Foundation; either version 2 of the License, or     *
 *   (at your option) any later version.                                   *
 *                                                                         *
 ***************************************************************************/
"""

# Languages of the documentation besides English (mkdocs.yml, i18n plugin):
# each one is published in a sub-folder named after its code
DOC_LANGUAGES = ("ar", "el", "es", "fr", "it", "pt", "ru", "zh")


def documentation_url(base_url, locale):
    """
    URL of the documentation in the language of the interface, English otherwise
    :param base_url: str, URL of the English documentation, e.g. 'https://autolayouttool.readthedocs.io/en/latest/'
    :param locale: str or None, QGIS locale, e.g. 'fr', 'fr_FR', 'pt_BR', 'zh-Hans'
    :return: str, e.g. 'https://autolayouttool.readthedocs.io/en/latest/fr/'
    """
    base_url = base_url if base_url.endswith("/") else base_url + "/"
    language = str(locale or "")[:2].lower()
    return f"{base_url}{language}/" if language in DOC_LANGUAGES else base_url
