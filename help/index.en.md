---
hide:
  - navigation
---

# AutoLayoutTool

![AutoLayoutTool logo](assets/AutoLayoutTool_logo.png){ align=right width=96 }

**AutoLayoutTool** is a QGIS plugin that creates a print layout in one click: a map of the area you
choose, with a legend, a scale bar and a north arrow. The size of the map is computed to fill the page
within the margins, and the orientation of the page (portrait or landscape) follows the shape of the
area.

[Get started](quickstart.md){ .md-button .md-button--primary }
[Install](install.md){ .md-button }

![AutoLayoutTool in action](https://raw.githubusercontent.com/sylsta/AutoLayoutTool/main/AutoLayoutTool/resources/help/AutoLayoutTool_visual_demo.gif)

## Three ways to choose the area

| Mode | Area of the map |
|---|---|
| Current extent | What the QGIS map shows |
| Rectangle | A rectangle you draw on the map |
| Layers extent | The extent of the layers you check in a list, with a buffer around them |

See [Creating a layout](usage/create.md) and [Layers extent](usage/layers.md).

## Main features

- Page orientation chosen from the shape of the area; page size from the settings or the QGIS default.
- Map as large as possible inside the margins, centred on the page.
- Legend with the visible layers and groups, scale bar in a suitable unit (m, km, ft, mi), north arrow.
- Placement of each element in a corner of the map, legend title, margin, layout name and page size
  set in the [settings](usage/settings.md).
- Round map scale (1:25 000, 1:50 000…) and legend limited to what the map shows; both can be turned off.
- QGIS 3.0 to 4.99, interface in English, Arabic, Chinese, French, Greek, Italian, Portuguese, Russian
  and Spanish.

## How to cite

If you use AutoLayoutTool in your work, please cite it:

> Théry, S. *AutoLayoutTool: one-click print layout creator for QGIS* [QGIS plugin]. CNRS, UMR 5281
> ART-Dev. <https://doi.org/10.13140/RG.2.2.25576.55047/1>

Add the version you used. The [CITATION.cff](https://github.com/sylsta/AutoLayoutTool/blob/main/CITATION.cff) file holds the full citation metadata; on
GitHub, the *Cite this repository* button gives the reference in APA and BibTeX.

Author: Sylvain Théry ([ORCID](https://orcid.org/0000-0001-5511-7343), [HAL](https://cv.hal.science/sylvain-thery),
[Google Scholar](https://scholar.google.fr/citations?user=n4aZu84AAAAJ)).
