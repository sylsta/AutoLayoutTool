# AutoLayoutTool
## One-click print layout creator : a QGIS 3/4 awesome plugin :)

[![QGIS.org](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fplugins.qgis.org%2Fplugins%2FAutoLayoutTool%2Fjson&query=%24.latest_version&label=QGIS.org%20version&color=4c1&logo=qgis&logoColor=white)](https://plugins.qgis.org/plugins/AutoLayoutTool/)
[![Downloads](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fplugins.qgis.org%2Fplugins%2FAutoLayoutTool%2Fjson&query=%24.downloads&label=Downloads&color=4c1)](https://plugins.qgis.org/plugins/AutoLayoutTool/#plugin-versions)
[![QGIS minimum version](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fplugins.qgis.org%2Fplugins%2FAutoLayoutTool%2Fjson&query=%24.versions%5B0%5D.qgis_min&label=QGIS&prefix=%E2%89%A5%20&color=589632)](https://plugins.qgis.org/plugins/AutoLayoutTool/#plugin-versions)
[![QGIS 3 and 4](https://img.shields.io/badge/QGIS-3%20%7C%204-589632?logo=qgis&logoColor=white)](https://qgis.org/)
[![Status: experimental](https://img.shields.io/badge/status-experimental-orange)](https://plugins.qgis.org/plugins/AutoLayoutTool/)
![Platforms](https://img.shields.io/badge/platform-Linux%20%7C%20Windows%20%7C%20macOS-lightgrey)
[![License: GPL-3.0-or-later](https://img.shields.io/badge/license-GPL--3.0--or--later-blue)](LICENSE)
[![CI](https://img.shields.io/gitlab/pipeline-status/sthery%2Ftelepilote_fr?gitlab_url=https%3A%2F%2Fgitlab.huma-num.fr&branch=main&logo=gitlab&label=CI)](https://gitlab.huma-num.fr/sthery/telepilote_fr/-/pipelines?ref=main)
[![Online services](https://img.shields.io/github/actions/workflow/status/sylsta/telepilote_fr/services.yml?branch=main&label=online%20services&logo=github)](https://github.com/sylsta/telepilote_fr/actions/workflows/services.yml)
[![Documentation](https://img.shields.io/readthedocs/telepilote-fr?label=docs&logo=readthedocs&logoColor=white)](https://telepilote-fr.readthedocs.io/)
[![Last commit](https://img.shields.io/github/last-commit/sylsta/telepilote_fr/main)](https://github.com/sylsta/telepilote_fr/commits/main)


Available in the [official Qgis plug-in repository](https://plugins.qgis.org/plugins/AutoLayoutTool/), it is best installed from the Qgis Desktop interface.

Documentation: <https://autolayouttool.readthedocs.io/>. Source code: [GitLab Huma-Num](https://gitlab.huma-num.fr/sthery/AutoLayoutTool), mirrored to [GitHub](https://github.com/sylsta/AutoLayoutTool).

Partially translated into français, english, español, português, русский, العربية , 中文 (see below for credits - work in progress).

See 'help menu' or look at [this animated gif](https://github.com/sylsta/AutoLayoutTool/blob/main/AutoLayoutTool/resources/help/AutoLayoutTool_visual_demo.gif) for visual help :)

This plugin creates in one click a map layout based on the extent of a QGIS project main window. It also adds a legend, a scale bar and a north arrow to the layout. The size of the map is calculated to occupy the maximum space on the page and the orientation of the page is determined by the extent of the map.

Cette extension permet de créer en un clic une mise en page basée sur l'étendue de la fenêtre principale d'un projet QGIS. Elle ajoute également une légende, une barre d'échelle et une flèche du nord à la mise en page. La taille de la carte est calculée pour occuper l'espace maximum sur la page et l'orientation de la page est déterminée par l'étendue de la carte.

该插件基于QGIS项目主窗口范围一键创建布局，同时它还为创建的布局添加了一个图例，比例尺和指北针。地图的尺寸以占据页面上的最大空间来计算的，而页面的方向由地图的范围所决定。


Translators: 闫兴成 yansuyang@hotmail.com (zh), Mohamed Saadi mosaadi7641@gmail.com (ar),  Sandrine Fréguin-Gresh (es), Ludivine Eloy (pt). Thanks guys !

## Development

The plugin itself is the `AutoLayoutTool/` folder (this folder is what ends up in the zip):

```text
AutoLayoutTool/      the QGIS plugin: plugin_main.py, core/ (layout logic), gui/ (dialogs, map tool),
                     toolbelt/ (settings, Qt/QGIS compatibility), resources/ (icons, translations, help)
tests/unit/          tests that do not need QGIS        tests/qgis/   tests that need QGIS
scripts/             translations, changelog of metadata.txt, upload to plugins.qgis.org
```

```bash
make install-dev   # development tools
make test          # unit tests (no QGIS needed)
make deploy DEPLOY_DIR=~/.local/share/QGIS/QGIS3/profiles/default/python/plugins
```
